shader_type sky;
uniform vec3 ust : source_color = vec3(0.17, 0.36, 0.68);
uniform vec3 ufuk : source_color = vec3(0.72, 0.80, 0.88);
uniform vec3 yer : source_color = vec3(0.34, 0.34, 0.32);
uniform float bulut = 0.5;
uniform float gece = 0.0;
uint h(uvec2 v){ v = v*1664525u+1013904223u; v.x += v.y*1664525u; v.y += v.x*1664525u; v ^= v>>16u; v.x += v.y*1664525u; return v.x^(v.x>>16u); }
float r(vec2 p){ return float(h(uvec2(ivec2(p)+ivec2(32768)))&65535u)/65535.0; }
float g(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(r(i), r(i+vec2(1,0)), f.x), mix(r(i+vec2(0,1)), r(i+vec2(1,1)), f.x), f.y); }
float fbm(vec2 p){ float s = 0.0, a = 0.5; for (int i = 0; i < 5; i++) { s += a*g(p); p = p*2.03+vec2(17.0, 9.0); a *= 0.5; } return s; }
void sky(){
	float y = EYEDIR.y; vec3 c = mix(ufuk, ust, pow(clamp(y, 0.0, 1.0), 0.5));
	if (y < 0.0) c = mix(ufuk*0.8, yer, clamp(-y*6.0, 0.0, 1.0));
	else { vec2 p = EYEDIR.xz/(y+0.18)*1.3; float b = smoothstep(1.0-bulut, 1.35-bulut*0.8, fbm(p)*1.35); float ic = fbm(p*1.3+vec2(0.12)); c = mix(c, mix(vec3(0.95), vec3(0.66, 0.70, 0.76), ic)*mix(1.0, 0.03, gece), b*smoothstep(0.02, 0.25, y)*0.8);
		if (gece > 0.5 && y > 0.05) { vec2 s = floor(EYEDIR.xz/(y+0.3)*260.0); float q = r(s); c += vec3(step(0.9975, q))*0.6*(1.0-b); } }
	if (LIGHT0_ENABLED) { float d = dot(EYEDIR, LIGHT0_DIRECTION); c += LIGHT0_COLOR*LIGHT0_ENERGY*(smoothstep(0.9994, 0.9998, d)*6.0+pow(max(d, 0.0), 350.0)*0.35)*(1.0-gece); }
	COLOR = c;
}
