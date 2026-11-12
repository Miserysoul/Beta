#define N 500

// x, y position of the light
uniform vec2 lightPosition;
// Size of light in pixels
uniform float lightSize;
uniform float conelightSize;
uniform vec2 lightDirection;
uniform float coneSize;
//uniform float coneAngle;
//uniform float coneAngle_less;

float terrain(vec2 samplePoint)
{
    float samplePointAlpha = texture(iChannel0, samplePoint).a;
    float sampleStepped = step(0.1, samplePointAlpha);
    float returnValue = 1.0 - sampleStepped;

    // Soften the shadows. Comment out for hard shadows.
    // The closer the first number is to 1.0, the softer the shadows.
    // returnValue = mix(0.95, 1.0, returnValue);
    return returnValue;
}

void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    // Distance in pixels to the light
    float distanceToLight = length(lightPosition - fragCoord);

    // Normalize the light direction vector
    vec2 normalizedLightDirection = normalize(lightDirection);
    float facingAmount = dot(normalize(fragCoord - lightPosition), normalizedLightDirection);

    // A 35° half-angle gives a 70° cone, with a soft 5° edge.
    float coneAmount = smoothstep(
    cos(radians(coneSize)),
    cos(radians(coneSize)),
    facingAmount
    );


    // Normalize the fragment coordinate from (0.0, 0.0) to (1.0, 1.0)
    vec2 normalizedFragCoord = fragCoord/iResolution.xy;
    vec2 normalizedLightCoord = lightPosition.xy/iResolution.xy;

    // Start the shadow ray just outside the surface pixel
    vec2 rayStart = fragCoord + normalize(fragCoord - lightPosition) * -5.0;
    vec2 normalizedRayStart = rayStart / iResolution.xy;


    // Start our mixing variable at 1.0
    float lightAmount = 1.0;

    lightAmount *= 1.0 - smoothstep(0.0, lightSize, distanceToLight);
    lightAmount += coneAmount;


    for(float i = 0.0; i < N; i++)
    {
        float t = (i + 1.0) / N;
        vec2 samplePoint = mix(normalizedRayStart, normalizedLightCoord, t);

        // Is there something there? If so, we'll assume we are in shadow
	    float shadowAmount = terrain(samplePoint);
        // Multiply the light amount.
        // (Multiply in case we want to upgrade to soft shadows)
        lightAmount *= shadowAmount;
    }

    // Find out how much light we have based on the distance to our light
    lightAmount *= 1.0 - smoothstep(0.0, conelightSize, distanceToLight);

    // Adjust lightAmount to always show the first wall
    //lightAmount = max(lightAmount, 0.5);

    fragColor = mix(vec4(0.0, 0.0, 0.0, 1.0), texture(iChannel1, normalizedFragCoord), lightAmount);
 
}

