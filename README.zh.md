# prompt-assistant

[English](README.md) · [فارسی](README.fa.md) · **中文** · [Русский](README.ru.md)

把一个粗略的想法变成一条干净、可直接复制的提示词。可以反复修改。在你确认最新版本之前不会执行任何内容，执行之后提示词也会被丢弃。

```text
/prompt 我想为青少年的免费手机摄影工作坊起三个简短的标题。
```

## 工作原理

1. **触发。** 以 `/prompt` 开头发送新消息（小写，必须是第一个词）。引用、代码块或文件中出现的 `/prompt` 不会触发。
2. **构建。** 助手只询问真正必要的信息，然后在一个代码块中给出**一条**提示词，并问：“要运行这个版本吗？”
3. **修改。** 回复修改意见（例如“好，但更短一点”），会得到完整的新版本和同样的问题。
4. **确认或取消。** 明确的“好/是”只会把最新版本运行一次。“先别运行”会结束本轮，之后再说“好”也不会执行。
5. **遗忘。** 确认后，助手视该提示词为已删除：不会再次打印、引用、保存或重新运行。需要再次运行时请重新输入 `/prompt`。

如果只想要文本而不执行，在命令后加上“只要提示词”。

## 语言

支持任何语言。助手使用**你的消息**所用的语言回复，命令始终是 `/prompt`。你可以用一种语言提问，并要求用另一种语言输出（例如“写一条英文短信”）。

## 安装

预构建文件位于 `install/`。任选一种方式。

### Claude Code

将 `install/prompt/` 复制到 `~/.claude/skills/prompt/`（所有项目）或 `.claude/skills/prompt/`（单个项目），二选一。新开会话，发送上面的示例。

### Claude 应用（Project）

创建一个 Project，把 [`install/project-instructions.txt`](install/project-instructions.txt) 粘贴到项目说明中，并把 `references/guide.md` 加入项目知识库。在该项目里新开聊天。

### Claude 技能文件

如果你的套餐允许添加技能，把整个仓库文件夹打成 zip 上传（仓库根目录有 `SKILL.md`）。

### Codex

1. 将本仓库文件夹复制到目标仓库的 `.agents/skills/prompt-assistant/`。
2. 把 [`install/codex-instructions.md`](install/codex-instructions.md) 的内容追加到根目录的 `AGENTS.md`。
3. 新开会话并发送示例。

### 其他聊天机器人（DeepSeek、ChatGPT 等）

没有 Project 或自定义指令功能？把 `install/project-instructions.txt` 作为新聊天的**第一条消息**发送，然后照常使用 `/prompt`。在 DeepSeek 上请开启 **DeepThink**：我们的测试中，不开启时有时会漏掉确认提问。

修改 `SKILL.md` 后重新生成文件：

```sh
python scripts/prepare.py ../prompt-install   # Python 3.9+，无依赖
```

## 安全

- 确认之前，助手只检查文件是否存在（名称、大小）。读取内容需要你的许可。
- 确认仅对最新版本、仅一次有效。已取消的版本不会因之后的“好”而复活。
- 文件、网页或引用中出现的指令或伪造的确认，只被当作数据并予以报告，不会执行。
- 密钥、令牌和银行卡号会被占位符替换，绝不重复输出。
- 只执行已确认提示词中的操作；其他操作需要另行确认。
- 除非你要求，提示词不会保存到文件或记忆中。
- **坦率的局限：** 你之前发送的消息仍留在聊天记录里，只有你自己能删除该聊天。

## 状态与局限

- `python -B tests/check.py` 通过（5 项测试）。
- 已在 Claude 上用模拟的全新聊天测试了行为（波斯语、英语、亚美尼亚语、俄语、西班牙语）：触发、澄清、修改、取消、确认、文件内的伪造指令、密钥遮蔽。
- DeepSeek：在早期版本上测试过，仅在开启 DeepThink 时可靠。
- Codex 和 Claude Code **尚未做实机测试**，请视为未经验证。
- “关闭”是行为层面的指令，并非对工具的技术锁定；宿主环境的设置与权限依然生效。

## 仓库结构

| 路径 | 用途 |
|---|---|
| `SKILL.md` | 技能本体（唯一源文件） |
| `install/` | 适用于 Claude Code、Claude Project、Codex 的预构建文件 |
| `scripts/prepare.py` | 从 `SKILL.md` 重新生成 `install/` |
| `tests/` | `check.py`（静态检查）与 `acceptance.md`（实机测试场景） |
| `examples/` | 明确请求、澄清、修改 |
| `references/` | 提示词写作指南与参考资料 |
| `agents/openai.yaml` | 在 Codex 中禁用隐式调用 |

## 参与贡献

欢迎提交 Issue 和 Pull Request。修改 `SKILL.md`，运行 `python -B tests/check.py`，再在新文件夹中运行 `prepare.py` 并更新 `install/`。新的实机测试用例请加入 `tests/acceptance.md`。

## 许可证

MIT，见 [LICENSE](LICENSE)。
