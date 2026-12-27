package com.deineko.traktorskladaika

import androidx.compose.runtime.Composable
import com.deineko.webgame.WebGameScreen

/** "Трактор-Складайка": a single offline HTML5 canvas page bundled in this module. */
@Composable
fun TraktorSkladaikaApp(onExitToHub: () -> Unit) {
    WebGameScreen(assetPath = "traktor_skladaika/index.html", onExitToHub = onExitToHub)
}
