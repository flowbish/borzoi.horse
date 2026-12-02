+++
title = "Forklift"
description = "Look at this forklift spin around in three dimensions. Isn't that dandy?"
+++

This is [a forklift](https://blockbenchworkshop.com/model/yair/packhorse-forklift), wow so cool! Look at the dragon spin in three dimensions. Isn't that dandy?

{% <rendering id="forklift" z={1200} y={400} yaw={135} pitch={35} > %}
<div class="node steer_spin">
{{ load_data(path="/models/forklift.divs") }}
</div>
{% </rendering> %}