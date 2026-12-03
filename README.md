# 我是挖洋镐的

<div align="center">
  <img src="logo.jpg" alt="我是挖洋镐的 Logo" width="120">
</div>

> 🎬 **我是挖洋镐的** 是以 [MoonTV](https://github.com/MoonTechLab/LunaTV) v100 版本 / [Helios](https://github.com/MoonTechLab/Helios) 为后端的客户端，保证原汁原味的同时，优化了移动端和桌面端操作体验。它基于 **Flutter** 构建，目前支持 Android、iOS、macOS 和 Windows 平台。

<div align="center">

![Flutter](https://img.shields.io/badge/Flutter-3.4.3+-02569B?logo=flutter)
![Dart](https://img.shields.io/badge/Dart-3.4.3+-0175C2?logo=dart)
![Android](https://img.shields.io/badge/Android-5.0+(API_21)-3DDC84?logo=android)
![iOS](https://img.shields.io/badge/iOS-13.0+-000000?logo=ios)
![macOS](https://img.shields.io/badge/macOS-11.0+-000000?logo=apple)
![Windows](https://img.shields.io/badge/Windows-10+-0078D6?logo=windows)

</div>

<details>
  <summary>点击查看移动端截图</summary>
  <img src="screenshot/Screenshot_1.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_2.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_3.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_4.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_5.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_6.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_8.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_7.png" alt="项目截图">
</details>

<details>
  <summary>点击查看 pc 端 / 宽屏设备截图</summary>
  <img src="screenshot/Screenshot_9.png" alt="项目截图">
  <img src="screenshot/Screenshot_10.png" alt="项目截图">
  <img src="screenshot/Screenshot_11.png" alt="项目截图">
  <img src="screenshot/Screenshot_12.png" alt="项目截图">
  <img src="screenshot/Screenshot_13.png" alt="项目截图">
  <img src="screenshot/Screenshot_14.png" alt="项目截图">
</details>

项目源码见 https://github.com/qqzwqq/zwSelene-Source

### 请不要在 B站、小红书、微信公众号、抖音、今日头条或其他中国大陆社交平台发布视频或文章宣传本项目，不授权任何“科技周刊/月刊”类项目或站点收录本项目。

---

## 📡 订阅地址（自动更新）

本分支自动聚合多个社区公开的 LunaTV / MoonTV **全量配置源**，**每 6 小时同步一次**。除上游 `full` 完整版配置外，还加入社区维护者整理并曾做过可用性筛选的补充清单；合并时会拆除 `?url=` 代理包装并按真实 API 地址去重，保留普通分类及上游明确标注的 **18+ 分类**。新增源仍须经过本项目每日健康检测。

| 类型 | 订阅地址 |
|---|---|
| **LunaTV Base58 订阅**（推荐） | [点击获取 merged.txt](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.txt) |
| **JSON 配置** | [点击获取 merged.json](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.json) |
| **源状态报告** | [查看 health-report.json](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/health-report.json) |
| **API 健康报告（每日自动检测）** | [查看 api-health-report.md](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/api-health-report.md) |
| **API 健康报告（JSON）** | [查看 api-health-report.json](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/api-health-report.json) |

**使用方法：** 复制对应订阅链接，在支持相应格式的客户端中添加为远程订阅即可。Base58 订阅适用于兼容 LunaTV 配置格式的客户端；JSON 文件可用于支持该配置结构的工具。

- 订阅源自动更新：每 6 小时执行一次，也支持在 [订阅聚合工作流](https://github.com/qqzwqq/zwSelene/actions/workflows/update-luna-sources.yml) 页面手动运行。
- API 健康检测：每日 UTC 03:17 自动检测聚合列表中的 API，也支持在 [每日 API 健康检测工作流](https://github.com/qqzwqq/zwSelene/actions/workflows/daily-api-health.yml) 页面手动运行。
- 聚合范围：包含上游全量配置中提供的普通影视、动漫、综艺及明确标注的 18+ 分类；18+ 内容仅限成年人使用，请勿向未成年人展示。上游未提供的内容不会凭空生成，源列表也不保证穷尽全网所有资源。
- 源来自第三方社区维护仓库，源可访问不代表内容一定可播放或获得授权；请遵守当地法律法规及上游项目说明。
- 报告文件在首次对应任务成功运行后生成；若报告暂时无法打开，可查看对应工作流的运行记录。
- API 健康报告检测的是列表接口 HTTP/JSON 响应，不等同于搜索、详情、播放地址或实际播放验证。

---

## ✨ 功能特性

### 🎯 核心功能
- **多源聚合搜索** - 支持多个视频源的聚合搜索，快速找到想看的内容
- **智能播放记录** - 自动记录播放进度，支持断点续播
- **个人收藏夹** - 收藏喜欢的影视作品，方便随时观看
- **多平台支持** - 支持电影、电视剧、动漫、综艺等多种内容类型
- **DLNA 投屏** - 大屏看片就是爽

### 🎨 用户体验
- **现代化 UI** - 基于 Material Design 3 的现代化界面设计
- **深色模式** - 支持深色/浅色主题切换，护眼更舒适
- **流畅动画** - 丰富的交互动画，提升使用体验

### 🔧 技术特性
- **高性能播放** - 移动端使用 Awesome Video Player + FVP 后端，桌面端使用 Media Kit，支持多种视频格式
- **智能缓存** - 图片缓存和数据缓存机制，提升加载速度
- **网络优化** - 支持 WebSocket 实时通信，响应更迅速
- **跨平台适配** - 针对不同平台优化的播放器和 UI 控件

## 📱 支持平台

- **Android** - 最低支持 Android 5.0 (API 21)
- **iOS** - 最低支持 iOS 13.0
- **macOS** - 最低支持 macOS 11.0 (Big Sur)
- **Windows** - 最低支持 Windows 10

## 📖 使用说明

### 首次使用
1. 启动应用后，系统会自动检查登录状态
2. 如未登录，会跳转到登录页面
3. 登录成功后进入主界面

### 主要功能
- **首页** - 查看热门内容、继续观看、个人收藏
- **搜索** - 多源聚合搜索，支持实时搜索建议
- **分类浏览** - 按电影、电视剧、动漫、综艺分类浏览
- **播放器** - 支持多种播放控制，自动记录播放进度

## 🏗️ 技术架构

### 核心技术栈
- **Flutter 3.4.3** - 跨平台 UI 框架
- **Dart 3.4.3** - 编程语言
- **Provider** - 状态管理
- **Dio** - HTTP 网络请求
- **FVP** - 播放器后端
- **Awesome Video Player** - 移动端播放器前端
- **Media Kit** - 桌面端播放器前端
- **Cached Network Image** - 图片缓存
- **DLNA Dart** - 投屏功能

## ⚠️ 免责声明

**重要提醒：**

1. **仅供学习交流** - 本项目仅用于技术学习和交流目的，不提供任何商业服务。

2. **内容来源** - 本应用聚合的内容来源于第三方平台，我们不对内容的合法性、准确性、完整性或可用性承担任何责任。

3. **版权声明** - 所有影视内容的版权归原作者和版权方所有，请用户自觉遵守相关法律法规，支持正版。

4. **使用风险** - 用户使用本应用所产生的任何直接或间接损失，开发者不承担任何责任。

5. **合规使用** - 请用户在使用过程中遵守当地法律法规，不得用于任何违法用途。

6. **数据安全** - 虽然我们重视用户隐私，但请用户自行承担数据安全风险。

**使用本应用即表示您已阅读并同意上述免责声明。**

## 🙏 致谢

- [MoonTV](https://github.com/MoonTechLab/LunaTV) - 后端服务支持
- [Flutter](https://flutter.dev/) - 跨平台开发框架
- 所有用户的支持
---

<div align="center">
  <p>如果这个项目对您有帮助，请给个 ⭐️ 支持一下！</p>
</div>

[![Star History Chart](https://api.star-history.com/svg?repos=MoonTechLab/Selene&type=Date)](https://www.star-history.com/#MoonTechLab/Selene&Date)
