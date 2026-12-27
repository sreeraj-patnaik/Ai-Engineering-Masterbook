"""Fit a rank-one change to a frozen linear map. CPU only."""
import torch

torch.manual_seed(4)
x = torch.randn(64, 6)
base = torch.randn(4, 6)
target = base + torch.randn(4, 1) @ torch.randn(1, 6)
a = torch.nn.Parameter(torch.randn(1, 6) * .1)
b = torch.nn.Parameter(torch.zeros(4, 1))
opt = torch.optim.Adam([a, b], lr=.05)
for step in range(301):
    pred = x @ base.T + (x @ a.T) @ b.T
    loss = (pred - x @ target.T).square().mean()
    if step in (0, 300):
        print(step, "MSE", f"{loss.item():.7f}")
    if step < 300:
        opt.zero_grad()
        loss.backward()
        opt.step()
torch.testing.assert_close(pred, x @ (base + b @ a).T, atol=1e-5, rtol=1e-5)
assert loss.item() < 1e-6
print("merge agrees")
