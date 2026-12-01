# Passport Rush 成片取得紀錄（film acquisition）— 2026-11-30

本檔為新檔，不覆蓋 `PASSPORT_RUSH_PREREQ_2026-11-30.md`。不含媒體、不含畫格。成片位元組不進 Git。

## 業主決定（Neon，widget answer to t43s508）

- Decision 1: ALLOWED to download the official Passport Rush film MP4 (asset 29e131bd-…, about 17.4 MB) for private_analysis only, NOT into Git, no public reuse.
- Decision 2 (how to get the official export): SKIPPED. Do nothing on it; it stays BLOCKED.
- Decision 8 (acceptance scope): wait for the full export. Do not pre-register PR-A1 or any acceptance.

本輪依 Decision 1 下載官方 `originalSrc` MP4；未啟動官方 Full Project export（仍 BLOCKED）；未預先登記 PR-A1 或任何 acceptance。沒有 Higgsfield 生成、沒有畫格級分析、沒有下載 S2／S3 或其他資產。

## 來源與下載

| 欄位 | 值 |
|---|---|
| Asset id | `29e131bd-0ff6-4edd-ac17-d427c8ef3be7` |
| 來源 URL（inventory `items[0].locators.originalSrc`；2026-11-26 已 HEAD） | `https://d2ol7oe51mr4n9.cloudfront.net/user_3GNcyaSCltezE7ot4WtRdn0jfo0/29e131bd-0ff6-4edd-ac17-d427c8ef3be7.mp4` |
| 方法 | 先 HTTP HEAD（不跟隨重新導向、無 cookie、無 Authorization），確認 200 後再 GET 同一 URL（`--max-redirs 0`） |
| 本輪 HEAD | HTTP/2 200、`Content-Type: video/mp4`、`Content-Length: 17401468`、`Last-Modified: Mon, 28 Sep 2026 19:18:44 GMT`（Asia/Taipei 2026-09-29 03:18:44）、ETag `"71060337d2c3bf0a8a8e7214fb5fd554"`；與 2026-11-26 HEAD 紀錄一致 |
| 本輪 GET | HTTP/2 200、同一 Content-Length／Last-Modified／ETag；無重新導向、無需登入 |
| 下載時間 | Asia/Taipei 2026-11-30 12:24:51（GET `Date` 為 04:24:51 GMT） |
| 範圍 | `private_analysis` only；不進 Git；不公開再利用 |

未使用其他 URL（包含未下載 HLS `src`）。未猜路徑，未做 auth trick。

## 位元組驗證

| 欄位 | 值 |
|---|---|
| 取得大小 | 17,401,468 bytes |
| 與 HEAD `Content-Length` | **MATCH**（17,401,468） |
| sha256 | `336a9343bce5c69ee77e81cc7fb6729f30ebcdf4097d9c81081153380f46caa4` |
| 私有路徑（box，不進 Git） | `/workspace/afp-private/passport_rush/film/29e131bd-0ff6-4edd-ac17-d427c8ef3be7.mp4` |
| 本機 ffprobe JSON（不進 Git） | `/workspace/afp-private/passport_rush/film/ffprobe_29e131bd-0ff6-4edd-ac17-d427c8ef3be7.json` |

## ffprobe 摘要（未抽畫格）

Container：`mov,mp4,m4a,3gp,3g2,mj2`（isom / iso2 / avc1 / mp41）；2 streams；format duration **287.552000** s；format bit_rate 484,127；encoder tag `Lavf62.12.102`。

**Video**（stream 0）：H.264 High、level 13、yuv420p、**coded / display 320×180**（非 inventory 所記 1920×1080）、24 fps（`avg_frame_rate` 與 `r_frame_rate` 皆為 24/1）、6,901 frames、duration **287.541667** s（與 inventory `duration_seconds` 一致）、bit_rate 416,164、無 B-frames；encoder tag `Lavc62.28.102 h264_videotoolbox`。

**Audio**（stream 1）：**PRESENT**。AAC LC、48,000 Hz、stereo（2 channels）、13,480 frames、duration 287.552000 s、bit_rate 63,848。此前 coverage `audio = UNKNOWN` 就「成片容器是否有音軌」而言，改為 **OBTAINED / PRESENT**。獨立音訊檔與官方音軌匯出仍未取得（NOT_RUN；本輪未另下載）。

### 解析度不一致（recorded，未另下載）

2026-11-26 inventory／S5 報告寫成片為 1920×1080。本檔 `originalSrc` 的實際 coded width×height 為 **320×180**。未跟進 HLS、未猜其他 URL、未做畫格檢查。1920×1080 位元流狀態：**NOT_OBTAINED**（從此一官方 `originalSrc` 得不到）。H04 畫格級對齊若需要 1080p，須另由 Neon 決定是否調查更高解析度來源（例如官方 export；Decision 2 仍為 SKIPPED／BLOCKED）。

## Drive（owner-only）

| 欄位 | 值 |
|---|---|
| AFP root | `1dk5YtJ0LDUVx4Hn-lvVo9rYu2KRV3WOJ` |
| 子資料夾 | `passport_rush`，id `11zB4GMG8D-KlpontX4loe8kacv4MXk5O`，parent 為 AFP root |
| 檔案 | `29e131bd-0ff6-4edd-ac17-d427c8ef3be7.mp4`，id `1VoRotIIAVjypQDM6LALBJH1XuuTll9Ro` |
| 連結 | https://drive.google.com/file/d/1VoRotIIAVjypQDM6LALBJH1XuuTll9Ro/view?usp=drivesdk |
| Drive `size` | 17,401,468（與本機 MATCH） |
| 上傳時間 | Asia/Taipei 2026-11-30 12:25:41（`createdTime` 2026-11-30T04:25:41.043Z） |
| 權限（檔案與資料夾皆查過 `get_file_permissions`） | 僅一筆：`type=user`、`role=owner`；檔案 metadata `shared=false`。**owner-only，未新增分享。** |

## 刻意未做

- 官方 Full Project export：Decision 2 SKIPPED，維持 BLOCKED。
- PR-A1 或任何 acceptance 預先登記：Decision 8，等待完整 export。
- 畫格級分析、scene cut、音訊分軌匯出。
- S2／S3 YouTube：維持身份核對 NOT_RUN，未下載。
- 生成、公開發佈、擴大分享、合併 `main`。

H03 仍為 CHECK／PARTIAL。H04 仍為 UNWIRED／NOT_RUN（成片位元組已在私人範圍取得，但官方 inventory／timeline／placement 與可能的 1080p 來源仍缺）。Parent Goal 仍 OPEN。
