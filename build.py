# 페이지 세 장을 같은 틀로 만듭니다: python3 build.py
ISSUES="https://github.com/flipclock-flippy/aether-site/issues"
LATEST="https://github.com/flipclock-flippy/aether-site/releases/latest"
CSS="""
:root{color-scheme:light dark;--bg:#fff;--fg:#1d1d1f;--sub:#5c5c63;--line:#dcdce0;--link:#0a63c9}
@media(prefers-color-scheme:dark){:root{--bg:#18181a;--fg:#f2f2f4;--sub:#a8a8b0;--line:#38383d;--link:#6db3ff}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.7 -apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;word-break:keep-all;overflow-wrap:anywhere}
main,header,footer{max-width:680px;margin:0 auto;padding:0 24px}
header{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;padding-top:24px;padding-bottom:24px}
header a.home{display:flex;align-items:center;gap:10px;font-weight:600;color:var(--fg);margin-right:auto}
a{color:var(--link);text-decoration:none}a:hover{text-decoration:underline}
h1{font-size:32px;line-height:1.3;margin:32px 0 12px}h2{font-size:21px;margin:40px 0 8px}
.sub{color:var(--sub)}section[lang=en]{border-top:1px solid var(--line);margin-top:64px}
li{margin:6px 0}a.dl{display:inline-block;margin:8px 0 4px;padding:10px 22px;border-radius:10px;background:var(--link);color:#fff;font-weight:600}a.dl:hover{text-decoration:none;opacity:.9}.note{font-size:15px;color:var(--sub)}footer{border-top:1px solid var(--line);margin-top:64px;padding-top:20px;padding-bottom:40px;color:var(--sub);font-size:14px}
"""
def page(name,title,ko,en):
    html=f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="icon" href="icon.png"><style>{CSS}</style></head><body>
<header><a class="home" href="./"><img src="icon.png" width="32" height="32" alt="">Aether</a>
<a href="privacy.html">개인정보처리방침</a><a href="terms.html">이용약관</a><a href="#en">English</a></header>
<main><section lang="ko">{ko}</section><section lang="en" id="en">{en}</section></main>
<footer><a href="{ISSUES}">문의 / Contact</a> · <a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a><br>
Aether는 Google 또는 Apple과 제휴하거나 보증을 받은 제품이 아닙니다. / Aether is not affiliated with or endorsed by Google or Apple.</footer>
</body></html>"""
    open(name,"w").write(html)

page("index.html","Aether — Mac 파일 관리자",f"""
<h1>Mac, iCloud, Google Drive를 한 창에서</h1>
<p class="sub">Aether는 여러 곳에 흩어진 파일을 한 창에서 찾고, 열고, 옮기는 macOS 파일 관리자입니다. macOS 14 이상에서 동작합니다.</p>
<p><a class="dl" href="{LATEST}">내려받기 (무료)</a></p>
<p class="note">Apple 실리콘·Intel Mac 공용 · Developer ID 서명, Apple 공증. DMG를 열고 Aether를 「응용 프로그램」 폴더로 끌어다 놓으세요.<br>
Google 로그인 때 「Google에서 확인하지 않은 앱」 화면이 나올 수 있습니다. 앱 이름이 Aether인지 확인한 뒤 「고급」을 눌러 계속하세요. AI 기능은 직접 발급한 API 키나 설치된 AI 도구로 씁니다.</p>
<h2>할 수 있는 일</h2>
<ul><li>이 Mac, 외장 디스크, iCloud Drive, Google Drive의 파일을 함께 탐색합니다.</li>
<li>탭과 분할 보기로 폴더를 나란히 놓고 파일을 복사하거나 옮깁니다.</li>
<li>여러 저장소를 한 번에 검색합니다.</li>
<li>원할 때만 AI로 문서를 요약하거나 폴더를 정리합니다.</li></ul>
<h2>Google Drive 권한을 쓰는 이유</h2>
<p>Google 계정으로 로그인하면 Aether는 Google Drive 파일을 보고, 수정하고, 만들고, 삭제할 수 있는 권한을 요청합니다. 파일 관리자로서 사용자가 이미 가진 파일을 목록으로 보여 주고, 열고, 이름을 바꾸고, 옮기고, 올리고, 휴지통에 넣는 데 필요합니다. 다른 목적으로는 쓰지 않습니다.</p>
<p>파일은 사용자의 Mac과 Google 사이에서 직접 오가며, Aether 개발자의 서버를 거치지 않습니다. 자세한 내용은 <a href="privacy.html">개인정보처리방침</a>에 있습니다.</p>
""",f"""
<h1>Your Mac, iCloud and Google Drive in one window</h1>
<p class="sub">Aether is a file manager for macOS 14 and later. It lets you find, open and move files that live in different places.</p>
<p><a class="dl" href="{LATEST}">Download (free)</a></p>
<p class="note">Universal (Apple silicon and Intel) · Signed with Developer ID and notarized by Apple. Open the DMG and drag Aether to Applications.<br>
Google may show an “unverified app” screen when you sign in. Check that the app name is Aether, then choose Advanced to continue. AI features use your own API key or an installed AI tool.</p>
<h2>What it does</h2>
<ul><li>Browses files on this Mac, external disks, iCloud Drive and Google Drive.</li>
<li>Shows folders side by side in tabs and split views so you can copy or move files.</li>
<li>Searches several storage locations at once.</li>
<li>Summarizes documents or organizes folders with AI, only when you ask.</li></ul>
<h2>Why Aether asks for Google Drive access</h2>
<p>When you sign in with Google, Aether requests permission to see, edit, create and delete your Google Drive files. As a file manager it needs this to list, open, rename, move, upload and trash the files you already have. It is not used for anything else.</p>
<p>Files travel directly between your Mac and Google and never pass through a server run by the Aether developer. See the <a href="privacy.html#en">privacy policy</a>.</p>
""")

page("privacy.html","개인정보처리방침 — Aether",f"""
<h1>개인정보처리방침</h1><p class="sub">시행일: 2026년 12월 14일</p>
<p>Aether 개발자는 사용자의 파일, Google 계정 정보, 사용 기록을 수집하지 않습니다. Aether는 개발자가 운영하는 서버가 없으며, 앱에 분석·광고·추적 도구가 들어 있지 않습니다.</p>
<h2>Google 사용자 데이터</h2>
<ul><li><b>접근하는 데이터:</b> Google Drive의 파일과 폴더, 이름·크기·수정일·공유 상태 같은 파일 정보, 계정 표시와 저장 용량 정보.</li>
<li><b>사용 목적:</b> 사용자가 앱에서 요청한 탐색, 검색, 미리보기, 열기, 올리기, 내려받기, 이름 변경, 이동, 삭제를 수행합니다.</li>
<li><b>저장:</b> 로그인 토큰은 이 Mac의 키체인에만 저장합니다. 미리보기나 열기를 위해 받은 파일은 이 Mac의 임시 폴더에 저장될 수 있습니다. 사용자가 내려받은 파일은 사용자가 정한 폴더에 남습니다.</li>
<li><b>공유:</b> 아래의 AI 기능을 사용자가 직접 실행한 경우를 빼고는 Google 사용자 데이터를 누구에게도 전송하지 않습니다. 판매하거나 광고에 쓰지 않습니다.</li></ul>
<h2>AI 기능을 사용할 때</h2>
<p>AI 기능은 선택 사항입니다. 사용자가 AI 엔진을 고르고 기능을 실행하면, 그 기능에 필요한 데이터가 이 Mac에서 선택한 AI 제공자로 직접 전송됩니다. Google Drive 파일도 포함될 수 있습니다.</p>
<ul><li><b>문서 요약·질문:</b> 파일 이름과 종류, 문서에서 추출한 본문 일부, 사용자의 질문.</li>
<li><b>폴더 정리·AI 검색:</b> 파일과 폴더의 이름, 종류, 위치, 수정일, 사용자의 검색어.</li>
<li><b>받는 곳:</b> 사용자가 고른 Google(Gemini), Anthropic(Claude), OpenAI, 사용자가 주소를 입력한 호환 서비스, 또는 사용자가 설치한 AI 명령줄 도구의 제공자. 로컬 LLM을 이 Mac에서 실행하면 데이터가 외부로 나가지 않습니다.</li></ul>
<p>전송된 데이터의 보관과 이용에는 해당 제공자의 약관과 개인정보처리방침이 적용됩니다. API 키는 이 Mac의 키체인에 저장합니다. 개발자는 Google 사용자 데이터를 AI 모델을 학습시키는 데 쓰지 않습니다.</p>
<h2>Google 정책 준수</h2>
<p>Aether가 Google API에서 받은 정보를 사용하고 다른 앱으로 전송하는 것은 <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API 서비스 사용자 데이터 정책</a>과 그 안의 제한적 사용(Limited Use) 요건을 따릅니다.</p>
<h2>데이터 삭제와 권한 해제</h2>
<ul><li>앱에서 로그아웃하면 저장된 로그인 토큰을 지우고 Google에 권한 해제를 요청합니다.</li>
<li><a href="https://myaccount.google.com/permissions">Google 계정 권한 페이지</a>에서 언제든지 접근을 끊을 수 있습니다.</li>
<li>임시 파일은 앱의 설정 › 고급·캐시에서 지울 수 있습니다.</li>
<li>AI API 키는 설정 › AI 엔진에서 입력란을 비우고 저장하면 지워집니다.</li></ul>
<h2>변경과 문의</h2>
<p>내용이 바뀌면 이 페이지와 시행일을 고칩니다. 문의는 <a href="{ISSUES}">문의 게시판</a>에 남겨 주세요. 누구나 볼 수 있는 곳이니 개인정보나 API 키는 적지 마세요.</p>
""",f"""
<h1>Privacy Policy</h1><p class="sub">Effective December 14, 2026</p>
<p>The Aether developer does not collect your files, Google account information or usage history. There is no server run by the developer, and the app contains no analytics, advertising or tracking tools.</p>
<h2>Google user data</h2>
<ul><li><b>Data accessed:</b> Google Drive files and folders; file details such as name, size, modified date and sharing status; account display and storage quota information.</li>
<li><b>Use:</b> To carry out the browsing, searching, previewing, opening, uploading, downloading, renaming, moving and deleting that you request in the app.</li>
<li><b>Storage:</b> Sign-in tokens are stored only in this Mac's Keychain. Files fetched for preview or opening may be kept in a temporary folder on this Mac. Files you download stay in the folder you choose.</li>
<li><b>Sharing:</b> Google user data is not transferred to anyone, except when you run an AI feature as described below. It is never sold or used for advertising.</li></ul>
<h2>When you use AI features</h2>
<p>AI features are optional. When you choose an AI engine and run a feature, the data it needs is sent directly from this Mac to the provider you chose. This can include data from Google Drive.</p>
<ul><li><b>Document summary and questions:</b> the file's name and type, part of the text extracted from it, and your question.</li>
<li><b>Folder organizing and AI search:</b> file and folder names, types, locations and modified dates, and your search text.</li>
<li><b>Recipients:</b> Google (Gemini), Anthropic (Claude), OpenAI, a compatible service whose address you entered, or the provider of an AI command-line tool you installed, whichever you chose. If you run a local LLM on this Mac, the data does not leave it.</li></ul>
<p>The provider's own terms and privacy policy apply to data sent to it. API keys are stored in this Mac's Keychain. The developer does not use Google user data to train AI models.</p>
<h2>Google policy compliance</h2>
<p>Aether's use and transfer of information received from Google APIs to any other app will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>
<h2>Deleting data and revoking access</h2>
<ul><li>Signing out in the app deletes the stored sign-in token and asks Google to revoke access.</li>
<li>You can remove access at any time on your <a href="https://myaccount.google.com/permissions">Google Account permissions page</a>.</li>
<li>Temporary files can be cleared in the app under Settings › Advanced.</li>
<li>To delete an AI API key, clear its field in Settings › AI Engine and save.</li></ul>
<h2>Changes and contact</h2>
<p>If this policy changes, this page and its effective date will be updated. Send questions through the <a href="{ISSUES}">contact board</a>. It is public, so do not post personal information or API keys.</p>
""")

page("terms.html","이용약관 — Aether",f"""
<h1>이용약관</h1><p class="sub">시행일: 2026년 12월 14일</p>
<p>Aether를 사용하면 이 약관에 동의하는 것으로 봅니다.</p>
<h2>사용</h2><p>자신이 접근할 권한이 있는 파일과 계정에만 Aether를 사용하세요. 법이나 Google, Apple, AI 제공자의 약관을 어기는 용도로 쓸 수 없습니다.</p>
<h2>파일에 대한 책임</h2><p>Aether는 사용자의 지시에 따라 파일을 옮기고, 바꾸고, 삭제합니다. 중요한 파일은 따로 백업하세요. AI의 요약과 정리 제안은 틀릴 수 있으니 실행하기 전에 확인하세요.</p>
<h2>외부 서비스</h2><p>Google Drive와 AI 서비스에는 각 제공자의 약관이 적용되며, 이용 요금은 사용자가 부담합니다. 외부 서비스가 바뀌거나 중단되면 일부 기능이 동작하지 않을 수 있습니다.</p>
<h2>보증과 책임의 범위</h2><p>Aether는 현재 상태 그대로 제공됩니다. 개발자는 법이 허용하는 범위에서 앱 사용으로 생긴 손해에 책임을 지지 않습니다. 법으로 제한할 수 없는 사용자의 권리에는 영향을 주지 않습니다.</p>
<h2>변경과 문의</h2><p>약관이 바뀌면 이 페이지와 시행일을 고칩니다. 문의는 <a href="{ISSUES}">문의 게시판</a>에 남겨 주세요.</p>
""",f"""
<h1>Terms of Use</h1><p class="sub">Effective December 14, 2026</p>
<p>By using Aether you agree to these terms.</p>
<h2>Use</h2><p>Use Aether only with files and accounts you are authorized to access. Do not use it to break the law or the terms of Google, Apple or your AI provider.</p>
<h2>Your files</h2><p>Aether moves, changes and deletes files on your instruction. Keep separate backups of important files. AI summaries and organizing suggestions can be wrong, so check them before you act on them.</p>
<h2>External services</h2><p>Google Drive and AI services are governed by their providers' terms, and you pay any fees they charge. Some features may stop working if those services change or end.</p>
<h2>Warranty and liability</h2><p>Aether is provided as is. To the extent the law allows, the developer is not liable for damage arising from use of the app. Rights that cannot be limited by law are not affected.</p>
<h2>Changes and contact</h2><p>If these terms change, this page and its effective date will be updated. Send questions through the <a href="{ISSUES}">contact board</a>.</p>
""")
