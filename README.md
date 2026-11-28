# 扫描脚本的停续和清理语义降级

卷宗与锁均为合成。操作会返回 opened、released 或 failed。一个操作标识和 scan 轮次共同限定回执。终端规格中的工作计数以模型外部原语为单位。

## 准备资料

`inputs` 保存本地合成源文本与独立运行场景。输入采用 UTF-8。JSON 资料记录目标能力、输入样本或演练事件。清单把每份文件与其内容绑定。

本机使用 Python 3.11 与标准库。资料清点与入口检查可直接运行。

```sh
python3 inventory.py inputs
python3 -m unittest discover -s tests -v
```
