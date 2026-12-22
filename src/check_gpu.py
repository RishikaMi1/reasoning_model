import torch 

print("Pytorch version:", torch.__version__)
print("MPS available:", torch.backends.mps.is_available())
print("MPS built:", torch.backends.mps.is_built())

if torch.backends.mps.is_available():
    device = torch.device("mps")
else:
    device = torch.device("cpu")

x = torch.randn(1000, 1000).to(device)
y = x @ x

print("Device:", device)
print("Tensor computation result:\n", y.shape)