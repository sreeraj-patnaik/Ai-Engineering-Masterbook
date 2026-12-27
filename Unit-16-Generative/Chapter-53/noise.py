"""Learn a small denoising autoencoder on horizontal and vertical bars."""
import torch
from torch import nn

torch.manual_seed(7)
torch.set_num_threads(1)
bars = torch.eye(8).unsqueeze(1).repeat(1, 8, 1)
all_bars = torch.cat((bars, bars.transpose(1, 2))).reshape(16, 64)
net = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 8),
                    nn.Linear(8, 32), nn.ReLU(), nn.Linear(32, 64), nn.Sigmoid())
opt = torch.optim.Adam(net.parameters(), lr=.01)
for _ in range(400):
    noisy = all_bars + .2 * torch.randn_like(all_bars)
    loss = (net(noisy) - all_bars).square().mean()
    opt.zero_grad()
    loss.backward()
    opt.step()
with torch.inference_mode():
    test = all_bars + .2 * torch.randn_like(all_bars)
    for data in (test, net(test)):
        print("MSE", round((data-all_bars).square().mean().item(), 5))
    for row in net(test)[3].view(8, 8):
        print("".join("#" if p > .5 else "." for p in row))
