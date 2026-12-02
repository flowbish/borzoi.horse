+++
title = "stuff ?"

[extra]
nav_title = "stuff ?"
+++

# My Stuff

## minecraft guys

`click to visit their page and learn more (maybe)`

<style>
.content {
    .guys {
        display: flex;
        width: 100%;
        flex-wrap: wrap;
    }

    .container {
        width: 200px;
        height: 200px;

        .camera {
            transition: --cam-yaw 0.1s;
        }

        display: flow-start;
    }

    .container:hover .camera {
        --cam-yaw: 45 !important;
    }
}
</style>

<div class="guys">
<a href="/models/squid/">
{{ <rendering id="squid" path="/models/squid.divs" projection={100} yaw={-135} pitch={16} y={100} z={500} /> }}
</a>
<a href="/models/fox/">
{{ <rendering id="fox" path="/models/fox.divs" projection={100} yaw={-135} y={250} pitch={16} z={500} /> }}
</a>
<a href="/models/horse/">
{{ <rendering id="horse" path="/models/horse.divs" projection={100} yaw={-135} y={250} pitch={16} z={500} /> }}
</a>
<a href="/models/skeleton-horse/">
{{ <rendering id="skeleton-horse" path="/models/skeleton-horse.divs" projection={100} yaw={-135} y={250} pitch={16} z={500} /> }}
</a>
<a href="/models/salmon/">
{{ <rendering id="salmon" path="/models/salmon.divs" projection={100} yaw={-135} y={250} pitch={16} z={500} /> }}
</a>
<a href="/models/borzoi/">
{{ <rendering id="borzoi" path="/models/borzoi.divs" projection={100} yaw={-135} y={250} pitch={16} z={500} /> }}
</a>
<a href="/models/iris/">
{{ <rendering id="iris" path="/models/iris.divs" projection={100} yaw={-135} y={220} pitch={16} z={700} /> }}
</a>
<a href="/models/forklift/">
{{ <rendering id="forklift" path="/models/forklift.divs" projection={100} yaw={-135} y={380} pitch={16} z={800} /> }}
</a>
</div>

## the octogon

<style>
.rotatable {
    animation-name: rotate;
    animation-duration: 4s;
    animation-iteration-count: infinite;
    animation-timing-function: linear;
    animation-play-state: paused;
}

.rotatable:hover {
    animation-play-state: running;
}

@keyframes rotate {
0% {
    transform: rotate(0);
}
100% {
    transform: rotate(360deg);
}
}
</style>
<img class="rotatable" src="the-octogon.png" alt="a octagonal cat" />