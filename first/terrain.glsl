// Shadertoy-style fragment shader for Arcade's Shadertoy helper.

float hash21(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
}

void mainImage(out vec4 fragColor, in vec2 fragCoord) {
    vec2 uv = fragCoord / iResolution.xy;

    // Stepped, uneven ground line.
    float groundY = 0.53
                  + 0.025 * sin(uv.x * 8.0)
                  + 0.012 * sin(uv.x * 21.0);
    groundY = floor(groundY * iResolution.y / 18.0) * 18.0
              / iResolution.y;

    // Sky gradient.
    vec3 sky = mix(vec3(0.30, 0.56, 0.78),
                   vec3(0.86, 0.87, 0.70),
                   smoothstep(0.0, 0.72, uv.y));

    // Sun and soft glow.
    vec2 sunPos = vec2(0.76, 0.79);
    vec2 sunDelta = (uv - sunPos) * vec2(iResolution.x / iResolution.y, 1.0);
    float sunDist = length(sunDelta);
    float glow = exp(-sunDist * 7.0);
    float disk = 1.0 - smoothstep(0.045, 0.052, sunDist);

    sky += vec3(1.0, 0.55, 0.16) * glow * 0.45;
    sky = mix(sky, vec3(1.0, 0.88, 0.48), disk);

    vec3 color = sky;

    if (uv.y <= groundY) {
        // Repeated square blocks underground.
        vec2 blockSize = vec2(26.0);
        vec2 pixel = fragCoord;
        vec2 block = floor(pixel / blockSize);
        vec2 inBlock = fract(pixel / blockSize);

        float variation = hash21(block);
        float depth = groundY - uv.y;

        vec3 dirt = mix(vec3(0.42, 0.24, 0.12),
                        vec3(0.58, 0.34, 0.17),
                        variation);
        vec3 stone = mix(vec3(0.27, 0.30, 0.31),
                         vec3(0.43, 0.44, 0.40),
                         variation);

        // Soil near the surface, deeper rock below.
        color = mix(dirt, stone, smoothstep(0.16, 0.32, depth));

        // A lighter strip of grass at the top edge.
        if (depth < 0.025) {
            color = mix(vec3(0.20, 0.47, 0.16),
                        vec3(0.38, 0.62, 0.22),
                        variation);
        } else if (depth < 0.075) {
            color = dirt;
        }

        // Dark block seams and slight top/left bevels.
        float seam = step(0.91, inBlock.x) + step(0.91, inBlock.y);
        color *= 1.0 - min(seam, 1.0) * 0.22;
        color *= 0.90 + 0.10 * step(inBlock.y, 0.12);

        // Warm light fades into the ground beneath the sun.
        float sunSide = exp(-abs(uv.x - sunPos.x) * 5.0);
        float surfaceLight = exp(-depth * 12.0) * sunSide;
        color += vec3(0.30, 0.19, 0.07) * surfaceLight;
    }

    fragColor = vec4(color, 1.0);
}

