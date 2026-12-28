/*
 * The SM logo, added to a modified version of Spotube (2026).
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 */

package org.spotube.spotube.resources

import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.graphics.vector.addPathNodes
import androidx.compose.ui.unit.dp

val SmLogo: ImageVector by lazy {
    val ink = SolidColor(Color.White)
    ImageVector.Builder(
        name = "SmLogo",
        defaultWidth = 44.dp,
        defaultHeight = 32.dp,
        viewportWidth = 194f,
        viewportHeight = 141f
    )
        .addGroup(translationX = -30f, translationY = -55f)
        .addPath(
            pathData = addPathNodes("M101 78C85 59 46 65 46 93C46 129 102 117 102 153C102 190 55 198 41 161"),
            stroke = ink, strokeLineWidth = 16f, strokeLineCap = StrokeCap.Round, strokeLineJoin = StrokeJoin.Round
        )
        .addPath(
            pathData = addPathNodes("M131 172V71L171 111L211 71V172"),
            stroke = ink, strokeLineWidth = 12f, strokeLineCap = StrokeCap.Round, strokeLineJoin = StrokeJoin.Round
        )
        .addPath(
            pathData = addPathNodes("M135.92 166.93A18 12 -34 1 1 106.08 187.07A18 12 -34 1 1 135.92 166.93Z"),
            fill = ink
        )
        .addPath(
            pathData = addPathNodes("M215.92 166.93A18 12 -34 1 1 186.08 187.07A18 12 -34 1 1 215.92 166.93Z"),
            fill = ink
        )
        .clearGroup()
        .build()
}
