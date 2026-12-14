# dist/

本目录全部由 `python3 tools/derive.py` 生成，不要手改。设计意图见 [../docs/architecture.md](../docs/architecture.md)，安装路径见 [../README.md](../README.md)。

## skills 通道

`agents-skills/everything-rust/` 与 `claude-skills/everything-rust/` 是真源目录的逐字节副本，正文未经任何转换。装到项目的 `.agents/skills/` 或 `.claude/skills/`，两个目录合起来覆盖已核实的七家。

## rules 通道

`rules/` 下每份文件是一个薄指针，摘要由生成器从真源 frontmatter 的 description 抽取。各文件的安装位置与它指向的 skill 目录路径一一对应，见 [../README.md 的 rules 表](../README.md)。

## 未核实项

Cursor 与 Windsurf 的支持状态、各自的证据缺口与兜底做法，见 [../README.md 的未核实项](../README.md#未核实项)。本目录不宣称它们可用。

## 校验

`manifest.json` 记录每份生成物的来源与内容哈希。`python3 tools/verify.py` 重算并比对，任何一字节漂移都让它退出非 0。
