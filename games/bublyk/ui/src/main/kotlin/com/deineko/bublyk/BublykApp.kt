package com.deineko.bublyk

import android.content.pm.ActivityInfo
import androidx.compose.runtime.Composable
import com.deineko.webgame.WebGameScreen

/** "Герої Карпат": offline HTML5 game; the page is generated from games/bublyk/web by build.py. */
@Composable
fun BublykApp(onExitToHub: () -> Unit) {
    WebGameScreen(
        assetPath = "bublyk/index.html",
        onExitToHub = onExitToHub,
        orientation = ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE,
    )
}
