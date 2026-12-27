"""A complete CPU decoder. Tiny authored grammar. No downloaded weights."""
from pathlib import Path
import tempfile
import torch
from torch import nn
from torch.nn import functional as F

T, C, H = 24, 32, 4
torch.manual_seed(7)
torch.set_num_threads(1)
train = "red fox runs. blue bird sings. red bird sings. blue fox runs. " * 25
valid = "blue fox runs. red bird sings. blue bird sings. red fox runs. " * 3
vocab = sorted(set(train))
ids = {c: i for i, c in enumerate(vocab)}


def encode(text):
    return torch.tensor([ids[c] for c in text], dtype=torch.long)


def batch(sequence, size=16):
    starts = torch.randint(len(sequence) - T, (size,))
    indices = starts[:, None] + torch.arange(T)
    return sequence[indices], sequence[indices + 1]


class Attention(nn.Module):
    def __init__(self):
        super().__init__()
        self.qkv = nn.Linear(C, 3 * C, bias=False)
        self.out = nn.Linear(C, C)
        self.register_buffer("allowed", torch.ones(T, T, dtype=torch.bool).tril())

    def forward(self, x):
        b, t, c = x.shape
        d = c // H
        assert c == C and c % H == 0
        q, k, v = [a.reshape(b, t, H, d).transpose(1, 2)
                   for a in self.qkv(x).chunk(3, dim=-1)]
        scores = q @ k.transpose(-2, -1) / (d ** .5)
        assert scores.shape == (b, H, t, t)
        weights = scores.masked_fill(~self.allowed[:t, :t], -torch.inf).softmax(-1)
        merged = (weights @ v).transpose(1, 2).reshape(b, t, c)
        return self.out(merged)


class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.att = nn.Sequential(nn.LayerNorm(C), Attention())
        self.ff = nn.Sequential(nn.LayerNorm(C), nn.Linear(C, 4 * C),
                                nn.GELU(), nn.Linear(4 * C, C))

    def forward(self, x):
        x = x + self.att(x)
        return x + self.ff(x)


class GPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.token = nn.Embedding(len(vocab), C)
        self.pos = nn.Embedding(T, C)
        self.layers = nn.Sequential(Block(), Block(), nn.LayerNorm(C))
        self.head = nn.Linear(C, len(vocab))

    def forward(self, tokens):
        b, t = tokens.shape
        assert 0 < t <= T
        x = self.token(tokens) + self.pos(torch.arange(t, device=tokens.device))
        logits = self.head(self.layers(x))
        assert logits.shape == (b, t, len(vocab))
        return logits

    @torch.inference_mode()
    def generate(self, prompt, steps=48, temperature=.8):
        if not prompt or temperature <= 0:
            raise ValueError("supply a nonempty prompt and positive temperature")
        x = encode(prompt)[None, :].to(self.token.weight.device)
        for _ in range(steps):
            scores = self(x[:, -T:])[:, -1, :]
            next_id = torch.multinomial((scores / temperature).softmax(-1), 1)
            x = torch.cat((x, next_id), dim=1)
        return "".join(vocab[int(i)] for i in x[0])


def loss(model, x, y):
    return F.cross_entropy(model(x).flatten(0, 1), y.flatten())


def main():
    model = GPT()
    opt = torch.optim.AdamW(model.parameters(), lr=.003)
    x, y = batch(encode(train))
    assert torch.equal(x[:, 1:], y[:, :-1])
    changed = x.clone()
    changed[:, 8:] = (changed[:, 8:] + 1) % len(vocab)
    torch.testing.assert_close(model(x)[:, :8], model(changed)[:, :8])
    fixed = batch(encode(valid))
    data = encode(train)
    print("vocabulary", len(vocab), "parameters", sum(p.numel() for p in model.parameters()))
    for step in range(201):
        if step in {0, 50, 200}:
            model.eval()
            with torch.inference_mode():
                print("step", step, "validation loss", round(loss(model, *fixed).item(), 4))
        if step == 200:
            break
        model.train()
        opt.zero_grad(set_to_none=True)
        current = loss(model, *batch(data))
        current.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.)
        opt.step()
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "gpt.pt"
        torch.save({"weights": model.state_dict(), "optimizer": opt.state_dict(),
                    "vocab": vocab, "step": step, "config": (T, C, H),
                    "rng": torch.get_rng_state()}, path)
        state = torch.load(path, map_location="cpu", weights_only=True)
        assert state["vocab"] == vocab and state["config"] == (T, C, H)
        restored = GPT().eval()
        restored.load_state_dict(state["weights"])
        resumed = torch.optim.AdamW(restored.parameters())
        resumed.load_state_dict(state["optimizer"])
        torch.set_rng_state(state["rng"])
        torch.testing.assert_close(model(x), restored(x))
        print("sample", restored.generate("red "))
        same_batch = batch(data)
        for net, optimizer in [(model, opt), (restored, resumed)]:
            net.train()
            optimizer.zero_grad(set_to_none=True)
            loss(net, *same_batch).backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1.)
            optimizer.step()
        torch.testing.assert_close(model(x), restored(x))
        print("causality, checkpoint and resumed step passed")


if __name__ == "__main__":
    main()
