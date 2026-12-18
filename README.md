# 華語教學備課系統

## 專案內容
- `index.html`：GitHub Pages 首頁（不含姓名或學號）
- `html_tools/`：5 個獨立 HTML/JavaScript 工具
- `streamlit_apps/`：3 個獨立 Streamlit Python 工具

## GitHub Pages 部署
1. 將本資料夾內容上傳到 GitHub repository 根目錄。
2. Repository → Settings → Pages。
3. Source 選 Deploy from a branch；Branch 選 `main`，資料夾選 `/root`，儲存。
4. 等待 GitHub Pages 部署完成，開啟網站首頁。
5. `index.html` 中的 `STREAMLIT_READING_URL`、`STREAMLIT_VOCAB_URL`、`STREAMLIT_SENTENCE_URL` 暫時是佔位網址。完成下方 Streamlit 部署後，替換成各自網址再 commit。

## Streamlit Cloud 部署（每個 app 各部署一次）
1. 將 GitHub repository 推送到 GitHub。
2. 開啟 https://share.streamlit.io/ 並登入。
3. New app → 選 repository、branch `main`。
4. Main file path 分別選：
   - `streamlit_apps/reading_quiz/app.py`
   - `streamlit_apps/vocab_quiz/app.py`
   - `streamlit_apps/sentence_builder/app.py`
5. 部署完成後複製三個網址，貼回首頁的三個佔位網址。

## 注意
- 教材資料庫內建的是少量示例，不是國教院官方完整分級資料；頁面提供官方參考連結，正式教學請核對官方資料。
- 圖像／影片工具產生的是提示詞，不會在本機直接生成圖像或影片。
- Streamlit 三個工具目前不呼叫付費 AI API；閱讀題由教師輸入，詞彙測驗依教師提供詞義產生干擾選項，句子排序由教師提供句子建立。
- 首頁沒有姓名或學號。若教師要求作者資料，請依課程規定在其他指定位置填寫。
