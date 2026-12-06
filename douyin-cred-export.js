// ============================================================
// 抖音网页凭证导出脚本（给小鲸鱼续期用）
// 用法：
//   1. 在浏览器打开 https://www.douyin.com 并确认是登录状态
//   2. 按 F12 打开开发者工具，切到 Console（控制台）
//   3. 把本文件全部内容粘贴进去，回车
//   4. 浏览器会下载 douyin-creds.json，把它上传给小鲸鱼即可
// 说明：
//   - 导出的核心是 localStorage 里的 security-sdk 五条
//     （ticket / ts_sign / client_cert / 私钥都在里面），
//     这是私信、评论、发布等写操作要用的凭证，过期就重跑一次。
//   - document.cookie 只能读到非 HttpOnly 的那部分，会话 cookie
//     读不到；cookie 真过期时小鲸鱼会另外让你从 Network 里
//     复制一条请求（Copy as cURL）补上。
// ============================================================
(() => {
  const ls = {};
  Object.keys(localStorage)
    .filter(k => k.startsWith('security-sdk/') || k === 'web_runtime_security_uid')
    .forEach(k => ls[k] = localStorage.getItem(k));
  const out = {
    _about: 'Douyin web credential export for Muse renewal. Upload this file to Muse.',
    exported_at: new Date().toISOString(),
    page: location.href,
    localStorage: ls,
    document_cookie: document.cookie
  };
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify(out, null, 2)], { type: 'application/json' }));
  a.download = 'douyin-creds.json';
  a.click();
  console.log('已导出 douyin-creds.json，security-sdk 条目', Object.keys(ls).length, '条，上传给小鲸鱼就行');
})()
