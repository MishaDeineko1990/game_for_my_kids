package com.deineko.bublyk

import androidx.compose.runtime.Composable
import com.deineko.webgame.WebGameScreen

/** "Бублик і друзі": offline HTML5 game; the page is generated from games/bublyk/web by build.py. */
@Composable
fun BublykApp(onExitToHub: () -> Unit) {
    WebGameScreen(assetPath = "bublyk/index.html", onExitToHub = onExitToHub)
}
