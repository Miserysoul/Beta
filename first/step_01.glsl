#define N 500

// x, y position of the light
uniform vec2 lightPosition;
// Size of light in pixels
uniform float lightSize;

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

    // Normalize the fragment coordinate from (0.0, 0.0) to (1.0, 1.0)
    vec2 normalizedFragCoord = fragCoord/iResolution.xy;
    vec2 normalizedLightCoord = lightPosition.xy/iResolution.xy;

    vec2 toLight = lightPosition - fragCoord;
    vec2 rayDirection = toLight / max(distanceToLight, 0.001);

    // Start the shadow ray just outside the surface pixel
    vec2 rayStart = fragCoord + rayDirection * 5.0;
    vec2 normalizedRayStart = rayStart / iResolution.xy;


    // Start our mixing variable at 1.0
    float lightAmount = 1.0;

    for(float i = 0.0; i < N; i++)
    {
        /*/ A 0.0 - 1.0 ratio between where our current pixel is, and where the light is
        float t = i / N;
        // Grab a coordinate between where we are and the light
        vec2 samplePoint = mix(normalizedFragCoord, normalizedLightCoord, t);
        */

        float t = (i + 1.0) / N;
        vec2 samplePoint = mix(normalizedRayStart, normalizedLightCoord, t);

        // Is there something there? If so, we'll assume we are in shadow
	    float shadowAmount = terrain(samplePoint);
        // Multiply the light amount.
        // (Multiply in case we want to upgrade to soft shadows)
        lightAmount *= shadowAmount;
    }

    // Find out how much light we have based on the distance to our light
    lightAmount *= 1.0 - smoothstep(0.0, lightSize, distanceToLight);

    /*/ We'll alternate our display between black and whatever is in channel 1
    vec4 blackColor = vec4(0.0, 0.0, 0.0, 1.0);

    // Our fragment color will be somewhere between black and channel 1
    // dependent on the value of b.
    fragColor = mix(blackColor, texture(iChannel1, normalizedFragCoord), lightAmount);
    */

    fragColor = mix(vec4(0.0, 0.0, 0.0, 1.0),
                texture(iChannel1, normalizedFragCoord),
                lightAmount);



    
}



/*
void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
   fragColor = texture(iChannel0, normalizedFragCoord);
   vec2 normalizedFragCoord = fragCoord/iResolution.xy;
}
*/


/*
void mainImage( out vec4 fragColor, in vec2 fragCoord )
{
    vec2 normalizedFragCoord = fragCoord/iResolution.xy;
    vec4 inColor = texture(iChannel0, normalizedFragCoord);
    if (inColor.a > 0.0)
        // Set to a red color
        fragColor = vec4(1.0, 0.0, 0.0, 1.0);
    else
        // Set to a blue color
        fragColor = vec4(0.0, 0.0, 1.0, 1.0);
}
*/