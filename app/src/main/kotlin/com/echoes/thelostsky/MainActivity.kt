package com.echoes.thelostsky

import android.os.Bundle
import android.webkit.*
import androidx.activity.addCallback
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.*
import androidx.webkit.WebViewAssetLoader

class MainActivity : AppCompatActivity() {
    private lateinit var web: WebView
    private var paused = false

    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val loader = WebViewAssetLoader.Builder()
            .addPathHandler("/assets/", WebViewAssetLoader.AssetsPathHandler(this)).build()
        web = WebView(this)
        web.settings.apply {
            javaScriptEnabled = true; domStorageEnabled = true
            allowFileAccess = false; allowContentAccess = false
            mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW
        }
        web.webViewClient = object : WebViewClient() {
            override fun shouldInterceptRequest(v: WebView, r: WebResourceRequest) = loader.shouldInterceptRequest(r.url)
            override fun shouldOverrideUrlLoading(v: WebView, r: WebResourceRequest) =
                r.url.host != "appassets.androidplatform.net"
            override fun onRenderProcessGone(v: WebView, d: RenderProcessGoneDetail): Boolean { recreate(); return true }
        }
        setContentView(web)
        WindowCompat.getInsetsController(window, web).apply {
            systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
            hide(WindowInsetsCompat.Type.systemBars())
        }
        // Belum ada menu pause: Back hanya menghentikan/melanjutkan game.
        onBackPressedDispatcher.addCallback(this) { paused = !paused; pause(paused) }
        web.loadUrl("https://appassets.androidplatform.net/assets/game/index.html")
    }

    private fun pause(p: Boolean) = web.evaluateJavascript("window.echoes?.pause($p)", null)
    override fun onPause() { pause(true); web.onPause(); super.onPause() }
    override fun onResume() { super.onResume(); web.onResume(); paused = false; pause(false) }
    override fun onDestroy() { web.destroy(); super.onDestroy() }
}
