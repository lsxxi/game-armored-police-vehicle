shader_type spatial;
render_mode unshaded;
uniform sampler2D g : source_color, filter_linear;
void fragment(){ ALBEDO = texture(g, vec2(1.0-UV.x, UV.y)).rgb*0.95; }
