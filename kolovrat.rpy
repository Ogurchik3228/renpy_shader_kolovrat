init -5 python:
    renpy.register_shader("kolovrat", variables="""uniform float u_time;
uniform vec2 u_virtual_size;""", fragment_300="""vec2 uv = u_virtual_size * (v_tex_coord - 0.5) / u_virtual_size.y;
float rot = u_time * 2.;
float cs = cos(rot), sn = sin(rot);
uv = mat2(cs, sn, -sn, cs) * uv;
uv.x = -uv.x;
float r = length(uv);
float a = atan(uv.y, uv.x);
const float PI  = 3.14159265359;
const float TAU = 6.28318530718;
vec3 col = vec3(0.96, 0.97, 0.99);
float rays = 8.0;
float sector = TAU / rays;
float aa = mod(a + sector * 0.5, sector) - sector * 0.5;
float innerRadius = -0.006;
float outerRadius = 0.47;
float thickness   = 0.072;
float bend = 0.0;
float curvedAngle = aa + bend * (r - innerRadius);
float spokeDist = abs(sin(curvedAngle)) * r;
float spokeMask = smoothstep(thickness, thickness - 0.006, spokeDist);
spokeMask *= smoothstep(innerRadius, innerRadius + 0.01, r);
spokeMask *= smoothstep(outerRadius, outerRadius - 0.01, r);
float capAngle = sector * .25;
float capcurvedAngle = (aa + 3.1*(r-innerRadius) - 0.9) + (aa + capAngle*0.2) - capAngle;
float capDist = abs(sin(capcurvedAngle)) * r;
float capMask = smoothstep(thickness * 0.75, thickness * 0.75 - 0.006, capDist);
capMask *= smoothstep(outerRadius - 0.12, outerRadius - 0.10, r);
capMask *= smoothstep(outerRadius, outerRadius - 0.01, r);
float mask = max(spokeMask, capMask);
vec3 symbolColor = vec3(0.0, 0.0, 0.0);
col = mix(col, symbolColor, mask);
gl_FragColor = vec4(col, 1.0);""")
label kolovrat:
    window hide
    scene image Solid("#fff")
    show image Transform(Solid("#000"), mesh=True):
        shader "kolovrat"
    $ renpy.pause(hard=True)