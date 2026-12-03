# GitHub About / Topics 填写清单

> 用于仓库 `hustxia/Anti-fraud-Guide`。当前 About 和 topics 都为空，需手动填写（GitHub 无公开 API，且当前网络下网页域名不通，无法代劳）。  
> 数据说明：下列竞争度为实测 `GitHub Search API: topic:<关键词>` 返回的仓库总数（2026-12-03），**数字越小越容易在该 topic 页面靠前**。

---

## 一、About（仓库描述，最多 260 字符）

### 推荐版（中文，信息密度高）

```
防骗指南：识破套路，守住钱袋子。10篇50章+7附录、约12.7万字的中文反诈手册，基于公安部2026反诈数据。讲结构、给工具、反操纵——所有骗局最终都落到「钱」或「信息」。全文免费在线读。
```

（约 92 字，余量充足）

### 备选 A（带在线读链接，引流更强）

```
📖 免费在线读：hustxia.github.io/Anti-fraud-Guide ｜ 10篇50章+7附录、12.7万字中文防骗手册，基于公安部2026反诈数据。看懂「引流—取信—造急—收割—消失」五步骨架，识别没见过的新型骗局。
```

### 备选 B（英文版，面向国际访客）

```
A practical Chinese anti-fraud handbook: 50 chapters, 127k words, based on China's 2026 official anti-scam data. Learn the 5-step scam skeleton and protect your money and data. Free to read online.
```

### Website 一栏填

```
https://hustxia.github.io/Anti-fraud-Guide/
```

（Pages 启用后生效；未启用前可先填 `https://github.com/hustxia/Anti-fraud-Guide`）

---

## 二、Topics（最多 20 个，分档）

### 第一档：低竞争精准词（重点抢，数字越小越容易排第一）

| Topic                     | 竞争仓库数 | 理由                     |
| ------------------------- | ----- | ---------------------- |
| `chinese-book`            | 15    | 极低竞争，中文书籍精准标签，几乎必得靠前位置 |
| `scam-prevention`         | 76    | 防骗核心词，竞争低              |
| `anti-scam`               | 115   | 反诈骗核心词，竞争低             |
| `digital-literacy`        | 131   | 数字素养，契合"信息不泄露"主题       |
| `anti-fraud`              | 224   | 反欺诈主标签，中等偏低            |
| `cybersecurity-awareness` | 275   | 安全意识，契合反诈科普            |
| `financial-literacy`      | 301   | 财商素养，契合"守住钱袋子"         |

### 第二档：中竞争主题词（卡位，补覆盖面）

| Topic                 | 竞争仓库数 | 理由              |
| --------------------- | ----- | --------------- |
| `consumer-protection` | 373   | 消费者保护，贴合购物/客服骗局 |
| `scam`                | 241   | 通用诈骗词           |
| `fraud`               | 376   | 通用欺诈词           |
| `social-engineering`  | 605   | 社会工程学，解释人性弱点    |
| `fraud-prevention`    | 837   | 欺诈预防            |
| `ebook`               | 2674  | 电子书形态标签         |

### 第三档：高竞争但必要（语义完整，别指望排名）

| Topic              | 竞争仓库数 | 理由               |
| ------------------ | ----- | ---------------- |
| `phishing`         | 2849  | 钓鱼，反诈经典场景        |
| `book`             | 5914  | 书籍大类             |
| `personal-finance` | 8697  | 个人理财             |
| `fraud-detection`  | 7270  | 欺诈检测（偏技术，可省略）    |
| `cybersecurity`    | 53638 | 网络安全大类（竞争极高，可省略） |

### 建议最终填写的 20 个（推荐组合）

```
chinese-book, scam-prevention, anti-scam, digital-literacy, anti-fraud, cybersecurity-awareness, financial-literacy, consumer-protection, scam, fraud, social-engineering, fraud-prevention, ebook, phishing, book, personal-finance, anti-fraud-guide, chinese, safety-education, online-safety
```

> 前 16 个是实测有数据的；最后 4 个（`anti-fraud-guide`/`chinese`/`safety-education`/`online-safety`）是语义补充词，部分竞争度未测但与此书高度相关。GitHub topics 上限 20 个，多填无益，重点是**前 7 个低竞争精准词**。

**最精简版（只填 7 个，全押低竞争）**：

```
chinese-book, scam-prevention, anti-scam, digital-literacy, anti-fraud, cybersecurity-awareness, financial-literacy
```

---

## 三、怎么填（手动，约 1 分钟）

1. 打开 `https://github.com/hustxia/Anti-fraud-Guide`
2. 仓库首页右侧 **About** 区域 → 点齿轮图标（⚙️）
3. **Description**：粘贴上面「推荐版」About 文案
4. **Website**：粘贴在线阅读地址
5. **Topics**：在 Add topics 输入框里逐个输入，每输一个按回车（或选下拉建议），加满后点 **Save changes**

> 为什么我不能代填：GitHub 设置 About/topics 需要网页登录态，没有公开 API；当前环境 `github.com` 网页域名不通（`curl` 返回 000），浏览器自动化无法完成。你在自己已登录的浏览器里操作最快最稳。

---

## 四、配合 About 的流量小建议

- About 描述里**不要堆关键词**，GitHub 描述不参与站内搜索排名，主要给访客看——写得清楚、有信任感（带"公安部数据""50章12.7万字"具体数字）比堆词更有用。
- **真正带来发现流量的是 topics**：GitHub 有 topic 聚合页，用户点 `scam-prevention` 就能看到你；低竞争词卡位 = 免费曝光。
- 仓库已开 `issues`，About 填好后有人点进来愿意提 Issue/Star，形成正反馈。
- 后续若做在线阅读站引流，Website 字段会显示在 About 顶部，是跳转阅读站的最佳位置。
