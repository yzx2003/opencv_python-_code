import matplotlib.pyplot as plt
import torch
from torch import nn
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
from d2l import torch as d2l

# 加载MNIST数据集
batch_size = 128
train_dataset = datasets.MNIST(root='./data', train=True, download=True, transform=transforms.ToTensor())
test_dataset = datasets.MNIST(root='./data', train=False, download=True, transform=transforms.ToTensor())
train_iter = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
test_iter = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

# 定义卷积神经网络
class SimpleCNN(nn.Module):
    def __init__(self):
        super(SimpleCNN, self).__init__()
        # 第一层卷积层，输入通道数为1(黑白图像)，输出通道数为32，卷积核大小为3x3，padding为1
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3, padding=1)
        self.relu1 = nn.ReLU()
        self.pool1 = nn.MaxPool2d(2, 2)  # 第一层池化层，池化窗口大小为2x2，步幅为2
        # 第二层卷积层，输入通道数为32，输出通道数为64，卷积核大小为3x3，padding为1
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.relu2 = nn.ReLU()
        self.pool2 = nn.MaxPool2d(2, 2)  # 第二层池化层，池化窗口大小为2x2，步幅为2
        self.flatten = nn.Flatten()  #将卷积层输出的多维数据展平为一维，以便输入全连接层
        self.fc1 = nn.Linear(64 * 7 * 7, 128)  # 全连接层，输入大小为64*7*7(卷积层二输出)，输出大小为128
        self.relu3 = nn.ReLU() #使用ReLU激活函数
        self.fc2 = nn.Linear(128, 10)  # 全连接层，输入大小为128，输出大小为10（对应于MNIST数据集中的10个数字类别）

    #实现模型的前向传播过程
    def forward(self, x):
        x = self.pool1(self.relu1(self.conv1(x)))
        x = self.pool2(self.relu2(self.conv2(x)))
        x = self.flatten(x)
        x = self.relu3(self.fc1(x))
        x = self.fc2(x)
        return x        #模型的输出是一个包含10个得分的向量，其中每个得分表示对应数字类别的置信度。

# 准备标签
def get_mnist_labels(labels):
    text_labels = ['0', '1', '2', '3', '4',
                   '5', '6', '7', '8', '9']
    return [text_labels[int(i)] for i in labels]

# 创建模型实例
net = SimpleCNN()

# 损失函数
loss = nn.CrossEntropyLoss()

# 优化器
optimizer = torch.optim.SGD(net.parameters(), lr=0.01)

# 训练模型
num_epochs = 15
d2l.train_ch3(net, train_iter, test_iter, loss, num_epochs, optimizer)

# 预测并显示图像和标签对比
def predict_ch3(net, test_iter, n=6):
    for X, y in test_iter:
        break
    trues = get_mnist_labels(y)
    preds = get_mnist_labels(net(X).argmax(axis=1))
    titles = [true + '\n' + pred for true, pred in zip(trues, preds)]
    d2l.show_images(X[0:n].reshape((n, 28, 28)), 1, n, titles=titles[0:n])
    plt.show()

# 使用训练好的模型进行预测并展示图像和标签对比
predict_ch3(net, test_iter)
