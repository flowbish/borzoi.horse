+++
title = "borzoi"
description = "this is a minecraft-style borzoi"
aliases = ["/borzoi"]

[extra]
hide_reading_time = true
icon = "icon.png"
+++

<div class="scroll-container">
{% <rendering id="borzoi" y={300} z={1000}> %}
<div class="node walk">
{{ load_data(path="/models/borzoi.divs") }}
</div>
{% </rendering> %}
<div class="scroller"><div class="scroll-y"><div class="scroll-x"></div></div></div>
<div>

<style>
.scroll-container {
    timeline-scope: --timeline-y, --timeline-x;

    position: relative;
}
.scroller {
    overflow-y: auto;
    insert: 0;
    height: 600px;
    width: 100%;

    position: absolute;
    top: 0px;
    scrollbar-width: none;
    opacity: 0;
    
    scroll-timeline-name: --timeline-y;
    scroll-timeline-axis: y;
}

.scroll-y {
    height: 4000vh;
    background: linear-gradient(transparent, white);
    overflow-x: auto;
        
    scroll-timeline-name: --timeline-x;
    scroll-timeline-axis: x;
}

.scroll-x {
    background: linear-gradient(to right, transparent, white);

    height: 100%;
    width: 4000vh;
}

@keyframes scroll-pitch {
    from {
        --cam-pitch: 0;
    }
    to {
        --cam-pitch: calc(10 * 360);
    }
}

#borzoi .camera-pitch{
    animation: scroll-pitch linear;
    animation-timeline: --timeline-y;
}

@keyframes scroll-yaw {
    from {
        --cam-yaw: 0;
    }
    to {
        --cam-yaw: calc(10 * 360);
    }
}

#borzoi .camera-yaw{
    animation: scroll-yaw linear;
    animation-timeline: --timeline-x;
}
</style>

> credits to [iris](https://ink.horse) for creating this model