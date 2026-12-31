# todo-cli

一个用 Python 标准库写的极简命令行待办工具，数据保存在本地 JSON 文件里，不需要安装任何第三方依赖。

## 功能

- `add`：添加一条待办
- `list`：查看全部待办
- `done`：把某条待办标记为已完成
- `remove`：删除某条待办

## 使用

```bash
python src/todo.py add "写周报"
python src/todo.py list
python src/todo.py done 1
python src/todo.py remove 1
```

默认数据文件是 `~/.todo.json`，也可以用 `--file` 指定：

```bash
python src/todo.py --file ./tasks.json add "读文档"
```

## 运行测试

```bash
python -m unittest discover -s tests -v
```

## 目录结构

```
.
├── src/todo.py        # 主程序
├── tests/test_todo.py # 单元测试
├── README.md
├── LICENSE
└── .gitignore
```
