"""Match NumPy in float64 before training the same network with autograd."""
import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from numpy_net import X, Y, initialize, step

torch.set_num_threads(1)
torch.manual_seed(7)
x, y = map(torch.from_numpy, (X, Y))
params = initialize()
model = nn.Sequential(nn.Linear(2, 8), nn.Tanh(), nn.Linear(8, 1)).double()
with torch.no_grad():
    for target, source in zip(model.parameters(), params):
        target.copy_(torch.from_numpy(source.T))
loss_fn = nn.BCEWithLogitsLoss()
expected, p, grads = step(params)
z = model(x)
np.testing.assert_allclose(z.sigmoid().detach().numpy(), p)
loss = loss_fn(z, y)
loss.backward()
for target, grad in zip(model.parameters(), grads):
    np.testing.assert_allclose(target.grad.numpy(), grad.T, atol=1e-12)
print("NumPy and torch agree on predictions and all gradients")
loader = DataLoader(TensorDataset(x, y), batch_size=4, shuffle=False)
opt = torch.optim.SGD(model.parameters(), lr=.2)
model.train()
for epoch in range(1500):
    for features, labels in loader:
        opt.zero_grad(set_to_none=True)
        loss = loss_fn(model(features), labels)
        loss.backward()
        opt.step()
    if epoch == 0:
        for target, start, grad in zip(model.parameters(), params, grads):
            np.testing.assert_allclose(target.detach().numpy(), (start - .2 * grad).T,
                                       atol=1e-12)
model.eval()
with torch.inference_mode():
    probs = model(x).sigmoid()
    print(probs.flatten().numpy().round(3))
    assert torch.equal(probs > .5, y.bool())
