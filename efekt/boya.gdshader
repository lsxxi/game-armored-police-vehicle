shader_type spatial;
// Metalik arac boyasi: pul (flake) + vernik + hafif yol tozu
uniform sampler2D resim : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform bool resimli = false;
uniform vec3 renk : source_color = vec3(0.1059, 0.4392, 0.6667);
uniform sampler2D dalga : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D kir : hint_default_white, filter_linear_mipmap, repeat_enable;
uniform vec3 ic_yon = vec3(0.0);   // bu yone bakan yuzler kabin ici: siyah kaplama
uniform float metal = 0.45;
uniform float puruz = 0.38;
uniform float vernik = 0.85;
uniform float toz = 0.16;
varying vec3 yp;
varying vec3 yn;
uint karma(uvec3 v){ v = v*1664525u+1013904223u; v.x+=v.y*v.z; v.y+=v.z*v.x; v.z+=v.x*v.y; v^=v>>16u; v.x+=v.y*v.z; return v.x; }
void vertex(){ yp = VERTEX; yn = NORMAL; }
void fragment(){
	vec3 a = resimli ? texture(resim, UV).rgb : renk;
	// cikartma (serit, yazi) metalik degil
	float mavi = smoothstep(0.10, 0.16, a.b - a.r);
	vec3 w = pow(abs(normalize(yn)), vec3(4.0)); w /= w.x+w.y+w.z;
	vec3 k = texture(kir, yp.zy*0.35).rgb*w.x + texture(kir, yp.xz*0.35).rgb*w.y + texture(kir, yp.xy*0.35).rgb*w.z;
	vec3 n = (texture(dalga, yp.zy*1.6).rgb*w.x + texture(dalga, yp.xz*1.6).rgb*w.y + texture(dalga, yp.xy*1.6).rgb*w.z);
	NORMAL_MAP = n; NORMAL_MAP_DEPTH = 0.35;
	float uzak = length(VERTEX);
	float pul = 0.0;
	if (uzak < 9.0) { ivec3 c = ivec3(floor(yp*1100.0)); pul = float(karma(uvec3(c+ivec3(100000)))&1023u)/1023.0; pul = (pow(pul, 10.0)-0.09)*(1.0-smoothstep(2.0, 9.0, uzak)); }
	float t = toz*smoothstep(0.42, 0.75, k.r)*0.35 + toz*0.5*(1.0-smoothstep(0.85, 1.5, yp.y))*smoothstep(0.3, 0.7, k.r);
	ALBEDO = mix(a*(1.0+pul*0.9*mavi), vec3(0.30, 0.27, 0.23), clamp(t, 0.0, 0.5)*0.35);
	METALLIC = metal*mix(0.12, 1.0, mavi)*(1.0-t);
	ROUGHNESS = clamp(puruz + (k.r-0.5)*0.18 + t*0.3, 0.12, 1.0);
	CLEARCOAT = vernik*(1.0-t); CLEARCOAT_ROUGHNESS = 0.20 + t*0.3;
	if (dot(normalize(yn), ic_yon) > 0.55) { ALBEDO = vec3(0.021, 0.022, 0.024); METALLIC = 0.0; ROUGHNESS = 0.72; CLEARCOAT = 0.0; }
	else if (dot(ic_yon, ic_yon) > 0.5 && ic_yon.y > -0.5 && abs(dot(normalize(yn), ic_yon)) < 0.34) { ALBEDO = vec3(0.012); METALLIC = 0.0; ROUGHNESS = 0.9; CLEARCOAT = 0.0; } // kapi araligi: siyah fitil
}
