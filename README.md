# Everything-Rust

把世界上任何信息——一条新闻、一段感情、一份财报、一次马桶堵了——用 Rust 代码戏诧地表达出来。产物是一个真能 `cargo run` 的最小 crate：代码本身是笑话，运行输出是第二个笑点，另附一段苹果发布会腔的「果味」发布说明。

灵感来自[《别他妈使用 Rust 重写 Minecraft 的东西了》](https://cubk.cn/articles/stop-rewriting-minecraft-stuff-with-llm)。本 skill 是这个笑话的自觉参与者：它自己就在干「把不该重写的东西用 Rust 重写」这件事，并且知道。

## 装到各家 agent

`dist/` 里是发布用的生成物，从唯一真源 `skills/everything-rust/` 生成，正文逐字节相同。拿哪一个目录取决于你的 agent 读哪个 skills 目录：

| 生成物 | 装到（项目级） | 装到（全局） | 覆盖的 agent |
| :- | :- | :- | :- |
| `dist/claude-skills/everything-rust/` | `.claude/skills/` | `~/.claude/skills/` | Claude Code、Cline、opencode、GitHub Copilot、Grok Build |
| `dist/agents-skills/everything-rust/` | `.agents/skills/` | `~/.agents/skills/` | Codex CLI、Gemini CLI、opencode、GitHub Copilot、Grok Build |

两个目录合起来覆盖已核实原生加载 `SKILL.md` 的七家。只装一个也够用：`.claude/skills/` 被五家读，`.agents/skills/` 被五家读，交集之外各补一家。

```sh
mkdir -p .claude/skills .agents/skills
cp -r dist/claude-skills/everything-rust .claude/skills/
cp -r dist/agents-skills/everything-rust .agents/skills/
```

各家还有自己的 skills 目录（`.gemini/skills/`、`.opencode/skills/`、`.cline/skills/`、`.github/skills/`、`.cursor/skills/`），把同一份副本放进去也成立。

### rules 通道

有些 agent 走 rules／instructions 而非 skills。`dist/rules/` 下每份文件是一个薄指针，只说「这里有个 skill、什么时候用它、正文在哪」，摘要由生成器从真源的 description 抽取。指针里的路径按安装位置写死，所以**指针和 skills 副本要成对安装**：

| 生成物 | 装到 | 配套要求 |
| :- | :- | :- |
| `dist/rules/cursor/everything-rust.mdc` | `.cursor/rules/everything-rust.mdc` | 需要 `.claude/skills/everything-rust/` |
| `dist/rules/copilot/everything-rust.instructions.md` | `.github/instructions/everything-rust.instructions.md` | 需要 `.claude/skills/everything-rust/` |
| `dist/rules/cline/everything-rust.md` | `.clinerules/everything-rust.md` | 需要 `.claude/skills/everything-rust/` |
| `dist/rules/agents/AGENTS.fragment.md` | 追加进项目 `AGENTS.md` | 需要 `.claude/skills/everything-rust/` |

`.mdc` 用 `description` + `alwaysApply: false`，落在「agent 读 description 后自行决定是否拉入」那一态；Copilot 的 `applyTo: "**"` 是按路径自动附加；Cline 无 frontmatter 即常开；AGENTS.md 片段是无 frontmatter 的兜底。

### 未核实项

**Cursor 与 Windsurf 的 skills 支持没有拿到厂商原文，本项目不宣称它们可用。** Cursor 的文档站当前重定向到 `docs.grok.com`，它自家的 skills 文档返回 404；已核实的是 Grok Build（Cursor 血统）的官方页面，Cursor 本身只有第三方汇总证据。Windsurf 的 `docs.windsurf.com` 在本机连接超时，第三方证据互相不一致。这两家请用 AGENTS.md 片段兜底 —— 它依赖的 AGENTS.md 约定是已核实的开放格式。上面那张 rules 表里的 `.mdc` 依据的是 Grok Build 的官方 rules 契约，它是否等同 Cursor 当前行为同样未核实。

### 改完主文本之后

```sh
python3 tools/derive.py    # 重新生成 dist/
python3 tools/verify.py    # 重算哈希并比对，退出码非 0 即漂移
```

生成物入库，所以校验真的比对内容而非依赖 gitignore。生成器只用 Python 3 标准库。设计意图见 [docs/architecture.md](docs/architecture.md)。

需要本机有 Rust 工具链（`cargo` 或至少 `rustc`）。没有的话用 [rustup](https://rustup.rs) 装一个。

## 怎么用

对 agent 说任何「把 X 用 Rust 重写」式的话，skill 会自动触发；也可以直接点名 everything-rust。输入什么都行：一句话、长文、URL、截图、数据表、聊天记录、抽象概念，甚至沉默。

产出固定两层：一个零依赖、只用 std、零注释的 crate（笑点全在类型和命名上），加一段果味发布说明。crate 只落在你指定的目录或临时目录，不碰你现有的项目。

代码里凡是宣称了编译期性质（move 之后原变量失效、生命周期约束、trait 约束拒绝不合格类型），都要额外拿出第三层证据：真的让编译器拒绝一次。本 skill 要祛魅的就是「README 里写质的飞跃、源码里拿不出证据」这种毛病，它自己不能犯。

## 真实示例

仓库 `examples/` 下有两个可直接运行的 crate：

- `rewrite-evangelism/` —— 技术类：降临派把一个好好干活的 Java 服务器重写成旷世神作。
- `one-goodbye/` —— 生活情感类：一次告别，move 语义，永久生效。

```console
$ cd examples/one-goodbye && cargo run
A promise was annotated with a lifetime of: until the heat death of the universe.
The compiler checked it. The compiler does not enforce it.
Goodbye moved 7 years out of scope. Effective: true. Cost at runtime: 0 ns.
The binding `us` no longer compiles. This is the fastest loss ever shipped.
The chat is never dropped. 0 unread messages leak quietly, forever.
Grief weighs 21 kg. We did not invent loss. We made it zero-cost.
```

### 「no longer compiles」的证据

上面那句是宣称，光打印出来不算数。每个示例都随 crate 交付一个反例文件（`refuted/`），里面是想把不可逆的事撤销掉的代码，由 `src/main.rs` 里一个 `#[cfg(any())]` 关掉的模块引入，所以平时 `cargo run` 照常。

把那一行 `#[cfg(any())]` 删掉再编译，编译器就会当场拒绝：

```console
$ cd examples/one-goodbye && cargo build   # 已去掉 #[cfg(any())]
error[E0382]: use of moved value: `us`
  --> src/../refuted/take_us_back.rs:5:6
   |
 3 | pub fn take_us_back(us: Us<'static>) -> (Us<'static>, crate::Goodbye) {
   |                     -- move occurs because `us` has type `Us<'_>`, which does not implement the `Copy` trait
 4 |     let goodbye_again = us.say_goodbye();
   |                            ------------- `us` moved due to this method call
 5 |     (us, goodbye_again)
   |      ^^ value used here after move
   |
note: `Us::<'promise>::say_goodbye` takes ownership of the receiver `self`, which moves `us`
  --> src/main.rs:14:20
   |
14 |     fn say_goodbye(self) -> Goodbye {
   |                    ^^^^
```

`rewrite-evangelism` 同理，反例想在重写之后把老服务器要回来：

```console
$ cd examples/rewrite-evangelism && cargo build   # 已去掉 #[cfg(any())]
error[E0382]: use of moved value: `server`
  --> src/../refuted/keep_the_old_server.rs:9:5
   |
 3 | pub fn keep_the_old_server(server: WorkingJavaServer) -> WorkingJavaServer {
   |                            ------ move occurs because `server` has type `WorkingJavaServer`, which does not implement the `Copy` trait
 4 |     let masterpiece = match AdventFaction::rewrite(server) {
   |                                                    ------ value moved here
...
 9 |     server
   |     ^^^^^^ value used here after move
   |
note: consider changing this parameter type in method `rewrite` to borrow instead if owning the value isn't necessary
  --> src/main.rs:23:24
   |
23 |     fn rewrite(server: WorkingJavaServer) -> Result<Masterpiece, WorkingJavaServer> {
   |        -------         ^^^^^^^^^^^^^^^^^ this parameter takes ownership of the value
   |        |
   |        in this method
note: if `WorkingJavaServer` implemented `Clone`, you could clone the value
  --> src/main.rs:3:1
   |
 3 | struct WorkingJavaServer {
   | ^^^^^^^^^^^^^^^^^^^^^^^^ consider implementing `Clone` for this type
   |
  ::: src/../refuted/keep_the_old_server.rs:4:52
   |
 4 |     let masterpiece = match AdventFaction::rewrite(server) {
   |                                                    ------ you could clone this value
```

拒绝理由必须正好是宣称的那条语义。反例若因为别的原因报错（比如 `unwrap` 要求 `Debug`），什么也没证明，得改到编译器确实为那条语义拒绝为止。

### 果味发布说明

每个 crate 目录里都有一份完整的发布说明，苹果发布会腔，一本正经地介绍一个荒谬产物：[one-goodbye](examples/one-goodbye/RELEASE-NOTES.md)、[rewrite-evangelism](examples/rewrite-evangelism/RELEASE-NOTES.md)。它和代码、运行输出、编译器拒绝一起构成一次完整交付。

`one-goodbye` 那份的开头长这样：

> 一次告别。永久生效。
>
> 移动语义。零成本抽象。告别在编译期完成：原绑定 `us` 从此不可用，编译器以 `E0382` 拒绝任何把它要回来的尝试，运行时开销为零。
>
> 我们没有发明失去。我们只是让它零成本。七年搬了个作用域，一天也没少疼。

吹嘘必须对该 crate 真实成立，且紧跟着一次自我祛魅 —— 少了祛魅就成了真诚营销，体裁就塌了。

## 更多

设计意图与不变量见 [docs/architecture.md](docs/architecture.md)。