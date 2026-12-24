shader_type spatial;
render_mode unshaded;
// Zirhli on panel: dis kamera goruntusu. kip 0 gunduz, 1 gece gorus, 2 termal
uniform sampler2D goruntu : source_color, filter_linear;
uniform sampler2D arayuz : source_color, filter_linear;
uniform int kip = 0;
uniform float parlak = 1.0;
void fragment(){
	vec2 u = UV;
	vec3 c = texture(goruntu, u).rgb;
	float l = dot(c, vec3(0.3, 0.59, 0.11));
	if (kip == 0) c = pow(c, vec3(1.32))*1.06*mix(0.62, 1.0, smoothstep(0.0, 0.26, u.y));
	if (kip == 1) { l = pow(clamp(l*5.0, 0.0, 1.0), 0.55); c = vec3(0.10, 0.95, 0.35)*l*0.85; }
	else if (kip == 2) { float t = pow(l, 0.5)*1.25-0.16-clamp((c.b-c.r)*3.0, 0.0, 0.55)+clamp((c.r-max(c.g, c.b))*2.0, 0.0, 0.5); t = clamp(t, 0.0, 1.0); c = mix(vec3(0.004, 0.0, 0.03), vec3(0.09, 0.005, 0.22), smoothstep(0.0, 0.25, t)); c = mix(c, vec3(0.50, 0.02, 0.16), smoothstep(0.22, 0.48, t)); c = mix(c, vec3(0.90, 0.22, 0.01), smoothstep(0.45, 0.68, t)); c = mix(c, vec3(1.0, 0.86, 0.35), smoothstep(0.65, 0.95, t)); }
	else if (u.x > 0.52 && u.x < 0.715) c = mix(c, c*vec3(0.25, 0.85, 0.85)+vec3(0.0, 0.05, 0.05), 0.38);
	vec4 a = texture(arayuz, u); c = mix(c, a.rgb/max(a.a, 0.001), a.a);
	c *= 0.96+0.04*sin(u.y*268.0*3.14159*2.0);
	vec2 k = abs(u-0.5)*2.0; c *= 1.0-0.22*pow(max(k.x, k.y), 8.0);
	ALBEDO = c*parlak;
}
