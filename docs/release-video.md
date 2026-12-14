# 发布视频脚本

一支 4 分 24 秒的发布片，苹果发布会腔，介绍 [Everything-Rust](../skills/everything-rust/SKILL.md)。

笑点来自反差：世界上最克制的产品发布会语言，一本正经地发布一个「把不该重写的东西用 Rust 重写」的工具，并且它自己知道这件事很荒谬。腔调全程不破功，唯一的裂缝是祛魅那一拍，而祛魅也在腔调里。

体裁规则见 [fruit-notes.md](../skills/everything-rust/references/fruit-notes.md)，手法库见 [rhetoric.md](../skills/everything-rust/references/rhetoric.md)，写作约定见 [AGENTS.md](AGENTS.md)。

## 声音与镜头

- 旁白：一个人，中低音，语速偏慢。句号处真的停。不加重音，不笑场，不解释笑话。
- 画面：白底黑字与全屏终端两种，硬切，无转场特效。字重克制，一行一个念头。
- 终端：真实录制，不预渲染，不打字机动画。光标该闪就闪。
- 音乐：极简钢琴单音，只在幕 1 与幕 8 出现。演示与编译器拒绝全程无音乐，只有键盘声和风扇声。
- 字幕分两种：**幻灯片字幕**是画面上的大字，**译字幕**是下三分之一小字，把终端里的英文输出译成中文。终端本身永远显示英文原文。

## 分镜总表

| 幕 | 时间码 | 时长 | 内容 | 果味节拍 |
|---|---|---|---|---|
| 0 | 0:00–0:14 | 14s | 冷开场：一篇文章的标题 | — |
| 1 | 0:14–0:36 | 22s | 产品揭示 | ① 产品揭示 |
| 2 | 0:36–1:02 | 26s | 能力节拍 | ② 能力节拍 |
| 3 | 1:02–1:40 | 38s | 演示：一次告别 | ② 能力节拍 |
| 4 | 1:40–2:24 | 44s | 编译器拒绝：`E0382` | ② 能力节拍 |
| 5 | 2:24–3:06 | 42s | 演示：旷世神作 | ② 能力节拍 |
| 6 | 3:06–3:32 | 26s | 吹嘘，紧接祛魅 | ③ 吹嘘 + ④ 祛魅 |
| 7 | 3:32–3:58 | 26s | 共谋声明 | ④ 祛魅延长 |
| 8 | 3:58–4:24 | 26s | 上市行与结尾祛魅 | ⑤ 上市行 |

---

## 幕 0｜冷开场（0:00–0:14）

**画面**　纯黑。第 2 秒，居中浮出一行标题，宋体，白色。停留 6 秒。第 9 秒淡出，留纯黑。

**幻灯片字幕**

> 《别他妈使用 Rust 重写 Minecraft 的东西了》

**旁白逐字稿**

（前 9 秒静默）

> 这是一篇文章的标题。
>
> 它是对的。
>
> （停一拍）
>
> 我们把它做成了一个工具。

**录制提示**　标题是灵感原文的中文标题，逐字取自 [README.md](../README.md) 第 5 行的链接文字。全片仅此一处粗话，且它是引用。不要加第二处。

---

## 幕 1｜产品揭示（0:14–0:36）

**画面**　硬切白底。中央一行黑字，停留 4 秒。随后换成三行短句，每行间隔 1.5 秒依次出现，不滚动。

**幻灯片字幕**

> 全新 Everything-Rust。

（切）

> 一条新闻。
>
> 一段感情。
>
> 一次马桶堵了。

**旁白逐字稿**

> 全新 Everything-Rust。
>
> （停两拍）
>
> 一个 skill。它把任何东西，重写成一个真能跑的 Rust crate。
>
> （停一拍）
>
> 任何东西。
>
> 一条新闻。一段感情。
>
> （停一拍）
>
> 一次马桶堵了。

**录制提示**　「一次马桶堵了」用完全相同的语气念，不许挑眉毛。这一句是整支片子的音准基准。

---

## 幕 2｜能力节拍（0:36–1:02）

**画面**　白底。三行能力短句依次出现。第 12 秒硬切到源码全屏，`examples/one-goodbye/src/main.rs` 第 22–24 行高亮，其余行降到 30% 灰。

**幻灯片字幕**

> 零依赖。
>
> 只用 std。
>
> 零注释。

（切源码）

```rust
struct TheChatWeNeverDeleted {
    unread_count: u32,
}
```

**旁白逐字稿**

> 零依赖。只用标准库。
>
> 代码里零注释。
>
> （停一拍）
>
> 笑点全部落在类型和命名上。
>
> （切源码，停两拍）
>
> 一个结构体，叫「我们从来没删的那个聊天记录」。
>
> 它有一个字段：未读消息数。
>
> （停一拍）
>
> 零。

**译字幕**　`TheChatWeNeverDeleted` → 我们从来没删的那个聊天记录

---

## 幕 3｜演示：一次告别（1:02–1:40）

**画面**　全屏终端。真实敲入命令，回车，输出六行一次性刷出。输出停住不动 12 秒，让观众读完。

**屏幕上真实出现的命令**

```console
$ cd examples/one-goodbye && cargo run
```

**屏幕上真实出现的输出**（逐字，取自实际运行）

```
A promise was annotated with a lifetime of: until the heat death of the universe.
The compiler checked it. The compiler does not enforce it.
Goodbye moved 7 years out of scope. Effective: true. Cost at runtime: 0 ns.
The binding `us` no longer compiles. This is the fastest loss ever shipped.
The chat is never dropped. 0 unread messages leak quietly, forever.
Grief weighs 21 kg. We did not invent loss. We made it zero-cost.
```

**旁白逐字稿**

> 一次告别。永久生效。
>
> （敲命令，回车，让输出自己刷完，静默 4 秒）
>
> 一句承诺，标注了生命周期。有效期到宇宙热寂。
>
> 编译器检查了它。编译器不负责兑现它。
>
> （停一拍）
>
> 七年，移出了作用域。生效：真。运行时开销：零纳秒。
>
> （停一拍）
>
> 聊天记录永不释放。零条未读，安静地泄漏，直到永远。
>
> （停一拍）
>
> 悲伤重二十一公斤。

**译字幕**（逐行对齐输出）

> 一句承诺被标注了生命周期，期限是：直到宇宙热寂。
>
> 编译器检查了它。编译器不强制执行它。
>
> 告别把七年移出了作用域。生效：true。运行时开销：0 纳秒。
>
> 绑定 `us` 从此不再编译。这是史上最快的一次失去。
>
> 聊天记录永不 drop。0 条未读消息安静地泄漏，直到永远。
>
> 悲伤重 21 公斤。我们没有发明失去。我们只是让它零成本。

**录制提示**　cargo 自己会在程序输出上方打三行状态（`Compiling` / `Finished` / `Running`），其中的路径与耗时随机器变化，照实留着，不要剪掉——真跑过的痕迹本身是内容。程序输出这六行必须与上面一字不差。

---

## 幕 4｜编译器拒绝：`E0382`（1:40–2:24）

全片的技术高点。无音乐。

**画面 A（1:40–1:52）**　全屏源码，`examples/one-goodbye/refuted/take_us_back.rs` 整份文件，五行。

```rust
use crate::Us;

pub fn take_us_back(us: Us<'static>) -> (Us<'static>, crate::Goodbye) {
    let goodbye_again = us.say_goodbye();
    (us, goodbye_again)
}
```

**旁白**

> 刚才那句「从此不再编译」，是一句宣称。
>
> （停一拍）
>
> 宣称需要见证。
>
> 这是反例。它想把我们要回来。
>
> （停一拍）
>
> 它五行。它永远不会运行。

**画面 B（1:52–2:00）**　切到 `src/main.rs` 第 36–39 行。光标选中第 36 行整行，删除。

删除前：

```rust
#[cfg(any())]
mod take_us_back {
    include!("../refuted/take_us_back.rs");
}
```

删除后：

```rust
mod take_us_back {
    include!("../refuted/take_us_back.rs");
}
```

**旁白**

> 平时它被一行恒假的门控关着。
>
> 我们去掉那一行。编译一次。

**画面 C（2:00–2:16）**　敲 `cargo build`，真实报错刷满屏。镜头不动，让观众读完。第 8 秒起，`error[E0382]` 与 `refuted/take_us_back.rs:5:6` 两处加黄色底框，其余不动。

**屏幕上真实出现的诊断**（逐字，取自实际编译）

```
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

**旁白**

> E0382。使用了已经移动的值。
>
> （停一拍）
>
> 箭头指着反例自己的第五行。
>
> 拒绝的理由，正好是我们宣称的那条语义。
>
> （停一拍）
>
> 一个因为拼错单词而报错的反例，什么也没证明。

**画面 D（2:16–2:24）**　把 `#[cfg(any())]` 那一行原样打回去，`cargo run`，六行输出照常刷出，末行下方叠一个小字 `exit 0`。

**旁白**

> 门控装回去。它照常跑。
>
> 退出码零。

**译字幕**

> 错误 E0382：使用了已移动的值 `us`
>
> 位置：反例文件第 5 行第 6 列
>
> `us` 因为这次方法调用被移动
>
> 此处在移动之后使用了该值

**录制提示**　这一幕必须真删真编译真恢复。恢复后 `cargo run` 必须 exit 0，否则不许收工。命令与校验见下方「录制前检查」。

---

## 幕 5｜演示：旷世神作（2:24–3:06）

**画面 A（2:24–2:52）**　全屏终端，敲命令，输出五行。

**屏幕上真实出现的命令**

```console
$ cd examples/rewrite-evangelism && cargo run
```

**屏幕上真实出现的输出**（逐字，取自实际运行）

```
The working server ticks every 50 ms. Nobody asked it to stop.
The Advent Faction delivers its masterpiece in 90ns.
Declared effort: 1000000000 Planck times, invoiced as 1000000 hours. Actual behavior change: None.
Ticks survived the rewrite: 5. Ticks improved: 0.
The int[][] cleared customs. It weighs 3-10 MB and speaks Java fluently.
```

**旁白逐字稿**

> 一台好好干活的 Java 服务器。每五十毫秒一跳。
>
> 没有人要求它停下。
>
> （停一拍）
>
> 降临派出品。旷世神作。
>
> （敲命令，回车，静默 3 秒）
>
> 我们宣布了一千兆普朗克时间的工程量。
>
> 开票一百万小时。
>
> （停一拍）
>
> 行为改变——
>
> （停两拍，让 `None` 单独占一拍）
>
> None。
>
> （停一拍）
>
> 五跳存活。零跳改善。
>
> int[][] 已顺利过海关。重三到十兆。母语仍是 Java。

**画面 B（2:52–3:06）**　硬切到第二份反例的拒绝诊断，只给前七行，停住 8 秒。

**屏幕上真实出现的诊断**（逐字，取自实际编译，节选前七行）

```
error[E0382]: use of moved value: `server`
  --> src/../refuted/keep_the_old_server.rs:9:5
   |
 3 | pub fn keep_the_old_server(server: WorkingJavaServer) -> WorkingJavaServer {
   |                            ------ move occurs because `server` has type `WorkingJavaServer`, which does not implement the `Copy` trait
 4 |     let masterpiece = match AdventFaction::rewrite(server) {
   |                                                    ------ value moved here
```

**旁白**

> 想把老服务器留下来，同一个错误码。
>
> （停一拍）
>
> 它已经在 `rewrite` 里被消费掉了。

**译字幕**

> 那台好好干活的服务器每 50 毫秒一跳。没有人要求它停下。
>
> 降临派交付了它的旷世神作，耗时 90 纳秒。
>
> 宣称工程量：1000000000 普朗克时间，开票 1000000 小时。实际行为改变：None。
>
> 熬过重写的跳数：5。被改善的跳数：0。
>
> int[][] 过了海关。它重 3-10 MB，Java 说得很流利。

**录制提示（重要）**　第二行的纳秒数是 `Instant::now()` 的真实测量，**每次运行都不同**。本机多次运行取到 77ns、88ns、90ns、99ns、108ns、164ns、172ns。上面贴的 90ns 是首次完整运行那一次的真实值。录制时以你自己那一条 take 的实际数字为准，旁白与译字幕都不要念死一个数——旁白稿里刻意没有念这个数字，保持这样。其余四行逐字固定。

---

## 幕 6｜吹嘘，紧接祛魅（3:06–3:32）

果味体裁的强制配对。两句之间只许一次呼吸，不许插画面、不许插音乐、不许停顿超过一拍。

**画面 A（3:06–3:18）吹嘘**　白底黑字，三行依次出现。

**幻灯片字幕**

> 零依赖。零 unsafe。零成本。
>
> 编译期担保。
>
> 运行时开销为零。

**旁白**

> 两个 crate。第三方依赖零个。unsafe 零处。
>
> 告别在编译期完成。原绑定从此不可用。
>
> 编译器以 E0382 拒绝任何把它要回来的尝试。
>
> 运行时开销为零。

**画面 B（3:18–3:32）祛魅**　硬切，同样白底黑字，字号与上一幕完全一致——祛魅不能被打折处理。

**幻灯片字幕**

> 我们没有发明失去。
>
> 我们只是让它零成本。

**旁白**（紧接着上一句，不留空）

> 我们没有发明失去。我们只是让它零成本。
>
> （停一拍）
>
> 七年搬了个作用域。
>
> 一天也没少疼。

**录制提示**　吹嘘逐条对本仓库真实成立：两份 `Cargo.toml` 的 `[dependencies]` 表为空；`examples/` 下 `.rs` 文件 `unsafe` 出现零次；`E0382` 是幕 4 与幕 5 实拍到的真实诊断。吹嘘与祛魅的文字取自 [one-goodbye/RELEASE-NOTES.md](../examples/one-goodbye/RELEASE-NOTES.md) 第 7、9 行。剪辑时若把这两拍分开，体裁就塌成真诚营销，整幕重剪。

---

## 幕 7｜共谋声明（3:32–3:58）

自嘲承重的那一幕。这里必须明确点破，不许藏。

**画面 A（3:32–3:44）**　白底。一行黑字，居中，停 6 秒。

**幻灯片字幕**

> 这个 skill 在干它嘲笑的事。

**旁白**

> 现在说清楚一件事。
>
> （停一拍）
>
> 那篇文章骂的是：把不需要重写的东西，用 Rust 重写。
>
> （停一拍）
>
> 这个 skill 的全部功能，就是把不需要重写的东西，用 Rust 重写。
>
> （停两拍）
>
> 它知道。

**画面 B（3:44–3:50）**　切到 `skills/everything-rust/SKILL.md` 第 8 行，只高亮末句。

**屏幕上真实出现的原文**（逐字，SKILL.md 第 8 行末句）

```
Self-mockery is load-bearing; a run with none has failed the genre.
```

**旁白**

> 主文本第八行写着：自嘲是承重的。一次没有自嘲的运行，体裁上算失败。

**画面 C（3:50–3:58）**　白底。两行数字。

**幻灯片字幕**

> 14 行。
>
> 永不运行。

**旁白**

> 为了让编译器说出一个「不」字，我们写了十四行注定不运行的代码。
>
> 一个反例五行。一个九行。
>
> （停一拍）
>
> 它们唯一的职责，是被拒绝一次。
>
> 这就是我们的全部工程量。

**录制提示**　14 = 5 + 9，两份反例文件的真实行数（`wc -l`）。这一幕不针对任何真实个人：靶子是技术迷信、抽象的「降临派」，和这个 skill 自己。原文里辱骂具体作者的段落一律不迁移。

---

## 幕 8｜上市行与结尾祛魅（3:58–4:24）

**画面 A（3:58–4:08）**　白底黑字，两行。钢琴单音进。

**幻灯片字幕**

> 今日发布。
>
> 凡 Rust 可编译之处，皆可原样重写。

**旁白**

> 今日发布。
>
> 凡 Rust 可编译之处，皆可原样重写。

**画面 B（4:08–4:20）**　硬切纯黑。中央只留幕 5 那一行输出的末段，等宽字体，白色。

**屏幕上真实出现的文字**（逐字，取自幕 5 输出第三行末段）

```
Actual behavior change: None.
```

**旁白**

> 换一门语言，事情不会变好。
>
> （停一拍）
>
> 错误信息会变得体面。
>
> （停两拍）
>
> 这已经是全部了。

**画面 C（4:20–4:24）**　纯黑，末帧小字，无旁白，钢琴单音收。

**幻灯片字幕**

> Everything-Rust
>
> 一个自觉的共犯。

**译字幕（末帧）**

> 实际行为改变：None。

---

## 果味五段自查

| 节拍 | 落在 | 真实成立依据 |
|---|---|---|
| ① 产品揭示 | 幕 1「全新 Everything-Rust。」 | skill 名与目录名一致 |
| ② 能力节拍 | 幕 2 / 3 / 4 / 5 | 零依赖、零注释、真实运行输出、真实诊断 |
| ③ 吹嘘 | 幕 6 画面 A | 空 `[dependencies]`；`unsafe` 零次；`E0382` 实拍 |
| ④ 祛魅（紧邻） | 幕 6 画面 B | 与吹嘘同呼吸、同字号，中间无插入 |
| ⑤ 上市行 | 幕 8 画面 A | 取自 rewrite-evangelism 发布说明第 13 行 |

自嘲承重点在幕 7 画面 A 明确点破一次；结尾祛魅在幕 8 画面 B，呼应灵感原文对「换个语言就有质的飞跃」的祛魅。

## 素材台账

每一处上屏的代码、输出与错误码的来源。行号对应当前工作树。

| 幕 | 上屏素材 | 来源 | 行 |
|---|---|---|---|
| 0 | 文章中文标题 | [README.md](../README.md) | 5 |
| 1 | 一条新闻 / 一段感情 / 一次马桶堵了 | [README.md](../README.md) | 3 |
| 2 | `struct TheChatWeNeverDeleted` | [one-goodbye/src/main.rs](../examples/one-goodbye/src/main.rs) | 22–24 |
| 2 | 未读数 0 | [one-goodbye/src/main.rs](../examples/one-goodbye/src/main.rs) | 59 |
| 3 | `cargo run` 六行输出 | [one-goodbye/src/main.rs](../examples/one-goodbye/src/main.rs) 的 `println!` | 48–49、53–57、60–63、66–69 |
| 4A | 反例全文五行 | [one-goodbye/refuted/take_us_back.rs](../examples/one-goodbye/refuted/take_us_back.rs) | 1–5 |
| 4B | `#[cfg(any())]` 门控 | [one-goodbye/src/main.rs](../examples/one-goodbye/src/main.rs) | 36–39 |
| 4C | `E0382` 诊断 | 去门控后 `cargo build` 实测；span 指向反例第 5 行与 main.rs 第 14 行 | — |
| 5A | `cargo run` 五行输出 | [rewrite-evangelism/src/main.rs](../examples/rewrite-evangelism/src/main.rs) 的 `println!` | 53、64–67、68–73、74–77、78 |
| 5A | 1000000000 普朗克时间 / 1000000 小时 | 同上，常量与除法 | 21、26 |
| 5A | `Actual behavior change: None.` | 同上，`qualitative_leap` 返回 `None` | 31–37、72 |
| 5B | `E0382` 诊断前七行 | 去门控后 `cargo build` 实测；span 指向反例第 9 行 | — |
| 6A | 空 `[dependencies]` | [one-goodbye/Cargo.toml](../examples/one-goodbye/Cargo.toml)、[rewrite-evangelism/Cargo.toml](../examples/rewrite-evangelism/Cargo.toml) | 6 |
| 6B | 我们没有发明失去……一天也没少疼 | [one-goodbye/RELEASE-NOTES.md](../examples/one-goodbye/RELEASE-NOTES.md) | 7、9 |
| 7B | Self-mockery is load-bearing… | [SKILL.md](../skills/everything-rust/SKILL.md) | 8 |
| 7C | 5 行 + 9 行 = 14 行 | 两份反例文件行数 | 全文 |
| 8A | 今日发布。凡 Rust 可编译之处，皆可原样重写。 | [rewrite-evangelism/RELEASE-NOTES.md](../examples/rewrite-evangelism/RELEASE-NOTES.md) | 13 |
| 8B | Actual behavior change: None. | 同幕 5A | 68–73 |

## 录制前检查

工具链在 `~/.cargo/bin`，不在默认 PATH。本机实测 `cargo 1.100.1`、`rustc 1.100.1`。

```sh
export PATH="$HOME/.cargo/bin:$PATH"
```

**两段演示**　各自 `cargo run`，与幕 3、幕 5 的输出逐字核对，确认 exit 0。

```sh
cd examples/one-goodbye && cargo run
cd ../rewrite-evangelism && cargo run
```

**编译器拒绝那一幕**　按 [SKILL.md](../skills/everything-rust/SKILL.md) 第 4 步走：删掉 `src/main.rs` 里 `#[cfg(any())]` 那一行，`cargo build` 拿到真实诊断，核对错误码与 span，然后把那一行原样打回去。

```sh
sha256sum src/main.rs > /tmp/before.sha
```

删门控 → `cargo build`（预期 exit 101，`error[E0382]`）→ 恢复门控 → 校验 → `cargo run`（预期 exit 0）。

```sh
sha256sum -c /tmp/before.sha
cargo run
```

校验不通过就不许开录：门控没恢复的示例 crate 跑不起来，演示当场砸。

**唯一会变的数字**　幕 5 第二行的纳秒数。以实际 take 为准，别念死。

## 边界

- 靶子限于现象、技术迷信、抽象角色（降临派）和这个 skill 自己。不出现任何真实可识别的个人。
- 粗话全片一处，在幕 0 的引用标题里。反差靠腔调的克制维持，不靠脏话密度。
- 演示只在 `examples/` 下跑，临时改动必须恢复原状。不装组件，不 commit，不 push。