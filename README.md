# One Immigration Solutions 英企國際：網站重新設計概念

這是 UX CIRCLES 為 One Immigration Solutions（英企國際，格拉斯哥 St Enoch Square）製作的**非官方**重新設計概念網站，並非該公司的官方網站。
官方網站：https://www.oneimmigrationsolutions.com/

- 線上版：https://uxcircles.github.io/oneimmigration/ （英文）、`/sc/`（簡體中文）、`/zh/`（繁體中文，香港用語）
- 每一頁頂部都有「Concept／概念」標示及 UX CIRCLES 署名，頁尾有「非官方概念設計」字句；每頁都有 `noindex`，`robots.txt` 禁止收錄，不會跟官方網站搶搜尋排名。

## 頁面

| 頁面 | 英文 | 簡體 | 繁體 |
|---|---|---|---|
| 首頁：地圖、服務、檢查服務、流程、語言、評語、到訪 | `index.html` | `sc/index.html` | `zh/index.html` |
| 簽證服務（家庭、BN(O)、永居、入籍、eVisa、其他、檢查服務） | `services.html` | `sc/services.html` | `zh/services.html` |
| 關於我們及全部評語 | `about.html` | `sc/about.html` | `zh/about.html` |
| 預約及到訪：地圖、聯絡方法、查詢表格 | `contact.html` | `sc/contact.html` | `zh/contact.html` |
| 私隱聲明（草稿）及圖片來源 | `privacy.html` | `sc/privacy.html` | `zh/privacy.html` |
| 404 | `404.html` | | |

## 如何修改

所有頁面由 `_build/pages.py` 產生（純 Python，無需安裝任何套件）。文字寫成 `L(英文, 簡體[, 繁體])`；沒有另寫繁體時，會用 OpenCC（s2hk）由簡體轉換，結果存於 `_build/zh_cache.json`，之後沒有 OpenCC 也能重建。

```bash
python3 _build/pages.py      # 重建全部 HTML
python3 _build/fonts.py      # 修改中文字後，重新子集化中文字型
```

修改 CSS 或 JS 後，請把 `pages.py` 內的 `V` 加一（避免手機讀取舊檔）。

## 設計概念

- **標誌元素：商標的藍色圓圈 O。** 商標「One」的 O 是一個藍色圓環加灰色向前三角形；辦公室門外 50 米就是格拉斯哥地鐵 St Enoch 站，地鐵標誌同樣是一個圓環。網站把這個圓環用在：首屏地圖上圍住辦公室的圓圈、地圖標記、favicon、流程「一個圈走完」的步驟圓點、清單符號、語言列表、頁首選單按鈕及 404 頁（「This page is off the circle」，圓環倒轉）。
- **首屏類型：`map-led`**（作品集中第一次使用）。整個首屏是一張用商標藍色繪製的 St Enoch Square 地圖，顯示由 St Enoch 地鐵站（1 分鐘）、Argyle Street 車站（5 分鐘）及格拉斯哥中央車站（7 分鐘）步行到 60 號的路線。免費諮詢只限親身到辦公室，所以「在哪裏」是首要資訊。地圖下有靜態圖片作後備。
- **字型：** Red Hat Display（標題，幾何圓潤，接近商標字款）、Atkinson Hyperlegible（內文；為易讀性而設計，對英語非母語的客人特別友善，數字 0 帶斜線，不會和 O 混淆，方便閱讀 IAA 編號及參考號碼）、Noto Sans SC／TC（中文，只保留用到的字）。
- **顏色：** 商標藍 `#3498db`（圖形用）及加深的 `#1b6aa8`（文字及按鈕，白底對比 5.7:1）、商標灰 `#8f9aa5`、墨藍 `#0f1d2b`、淺藍底 `#eef4f9`；地鐵橙 `#e8590c` 只在地圖上標示地鐵站。
- **標題：** One adviser, from first visa to British passport ／ 由签证到入籍，同一位顾问陪你走完（評語幾乎全部提到 Jacqueline，原網站亦強調 "direct access to your advisor"）。
- **與之前作品的分別：** 上一個移民顧問網站 Elite Immigration 是 `tool-first`、Sora／Onest、靛藍加紅；同在格拉斯哥的 Chung & Rea 是 `document-object`、Young Serif、米白。這個網站首屏是地圖，沒有拱形相框、沒有浮動標籤、沒有數字統計列，標題沒有斜體或彩色強調字。相似度檢查：PASS。

## 首頁字數及圖片

約 425 字（英文）；10 個圖像（地圖 + 8 張相片 + 檢查清單），圖片約佔首頁 50%。

## 資料來源（2026 年 12 月 12 日讀取 oneimmigrationsolutions.com）

- 地址、電話、WhatsApp、電郵、辦公時間、what3words、停車：Contact Us 頁
- IAA 註冊編號 F201700020、服務、固定收費、文件檢查、即日簽證、語言（普通話、粵語、馬來語）：首頁及 About Us
- 「每星期只有 3 個免費諮詢名額」、須預約、免費諮詢不屬具體法律意見：Free Consultation 頁
- 檢查服務內容（銀行月結單過期一天的例子）：Visa Application Checking Service 頁
- 家庭簽證收入門檻 £29,000／存款 £88,500（2024 年 4 月 11 日起）：UK Family Visas 頁
- 評語：Reviews 頁，逐字引用（只作刪節，沒有修改文法）
- 網上預約連結（vCita）：原網站 Contact／Free Consultation 頁
- 步行路線：routing.openstreetmap.de（中央車站 595 米、Argyle Street 398 米、地鐵站 50 米，以每分鐘 80 米計）

## 需要客戶確認

- **郵遞區號**：原網站寫 G1 4AG，OpenStreetMap 顯示 60 St Enoch Square 為 G1 4DH。
- **微信**：原網站的微信按鈕連到 `weixin://dl/chat?{00447788882290}`，無法使用；本網站暫時寫「加 +44 7788 882290」，請確認微信號。
- **即日簽證**：沿用原網站「部分個案可經內政部優先服務即日獲批」的說法，請確認仍然提供。
- **畢業生簽證**：原網站寫 2 年；本網站加上「2027 年 1 月 1 日起申請改為 18 個月」（2025 年 10 月移民規則修訂），請按最新 GOV.UK 資料確認。
- **永居改革**：只寫「內政部正在改革永居制度，合資格年期可能改變」，沒有寫具體年數。
- 團隊介紹只提及 Jacqueline（評語及電郵 jac@ 所見），沒有虛構職銜或資歷；如有團隊相片，可加入 About 頁。
- 私隱聲明為草稿，須由公司審閱。

## 圖片來源

| 檔案 | 來源 | 授權 | 是否客戶自己的 |
|---|---|---|---|
| `st-enoch-subway-dusk.webp` | “Former Glasgow Subway St. Enoch station building”，interbeat，Flickr（經 Openverse） | CC BY 2.0 | 否 |
| `st-enoch-station-rain.webp` | “Glasgow St Enoch tube station”，Hugh Llewelyn，Flickr | CC BY-SA 2.0 | 否 |
| `glasgow-merchant-city.webp` | “merchant city & beyond”，_gee_，Flickr | CC BY 2.0 | 否 |
| `subway-roundel.webp` | “Glasgow Subway modern design”，neate photos，Flickr | CC BY 2.0 | 否 |
| `subway-train.webp` | “Glasgow Subway”，Reading Tom，Flickr | CC BY 2.0 | 否 |
| `passport-stamps.webp` | “Malaysia, Macau, and Hong Kong passport stamps”，mroach，Flickr | CC BY-SA 2.0 | 否 |
| `rings.webp` | “Rings”，Carlos Gracia，Flickr | CC BY 2.0 | 否 |
| `clyde-glasgow-bridge.webp` | “Clyde River from the Glasgow Bridge”，string_bass_dave，Flickr | CC BY-SA 2.0 | 否 |
| `hong-kong.webp` | 原網站 `hong-kong-915080_1920.jpg`（Pixabay） | Pixabay licence | 是（取自客戶網站） |
| `map-static.webp` | 本網站地圖截圖：© OpenStreetMap contributors、OpenFreeMap、OpenMapTiles | ODbL | — |

相片會應客戶要求更換或移除。地圖程式：MapLibre GL JS（BSD，`assets/vendor/maplibre/`）。
