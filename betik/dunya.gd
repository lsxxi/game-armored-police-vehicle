class_name Dunya
extends Node3D
static var karanlik := false
## Jandarma karakolu avlusu ve cevre yolu
var gunes := DirectionalLight3D.new(); var ay := DirectionalLight3D.new(); var env := Environment.new(); var gok := ShaderMaterial.new(); var gece := false; var lambalar := []
func m(renk: String, p := .85, d := "", ol := .25, n := "") -> StandardMaterial3D:
	var s := StandardMaterial3D.new(); s.albedo_color = Color(renk); s.roughness = p
	if d != "": s.albedo_texture = load("res://doku/" + d); s.uv1_triplanar = true; s.uv1_world_triplanar = true; s.uv1_scale = Vector3.ONE * ol
	if n != "": s.normal_enabled = true; s.normal_texture = load("res://doku/" + n); s.normal_scale = .7
	return s
func kutu(b: Vector3, p: Vector3, mt: Material, kati := true, ust: Node = self) -> Node3D:
	var i := MeshInstance3D.new(); var x := BoxMesh.new(); x.size = b; i.mesh = x; i.material_override = mt
	if not kati: ust.add_child(i); i.position = p; return i
	var s := StaticBody3D.new(); var c := CollisionShape3D.new(); var h := BoxShape3D.new(); h.size = b; c.shape = h; s.add_child(c); s.add_child(i); ust.add_child(s); s.position = p; return s
func duz(b: Vector2, p: Vector3, mt: Material, don := 0.) -> void:
	var i := MeshInstance3D.new(); var x := PlaneMesh.new(); x.size = b; i.mesh = x; i.material_override = mt; add_child(i); i.position = p; i.rotation.y = don; i.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
func _ready() -> void:
	var w := WorldEnvironment.new(); w.environment = env; add_child(w); gok.shader = load("res://efekt/gok.gdshader"); var s := Sky.new(); s.sky_material = gok; s.radiance_size = Sky.RADIANCE_SIZE_256; env.sky = s; env.background_mode = Environment.BG_SKY; env.ambient_light_source = Environment.AMBIENT_SOURCE_SKY
	env.tonemap_mode = Environment.TONE_MAPPER_FILMIC; env.tonemap_white = 2.2; env.tonemap_exposure = .95; env.ssao_enabled = true; env.ssao_radius = .24; env.ssao_intensity = 3.6; env.ssao_detail = 1.; env.ssao_light_affect = .5; env.ssil_enabled = true; env.ssil_intensity = .6; env.glow_enabled = true; env.glow_intensity = .55; env.glow_bloom = .02; env.glow_hdr_threshold = 1.3; env.fog_enabled = true; env.fog_density = .0011; env.fog_sky_affect = .0; env.fog_aerial_perspective = .5
	add_child(gunes); gunes.rotation_degrees = Vector3(-44, -122, 0); gunes.shadow_enabled = true; gunes.directional_shadow_max_distance = 110.; gunes.directional_shadow_blend_splits = true; gunes.light_angular_distance = .6; gunes.light_specular = .16; gunes.shadow_blur = 1.2; add_child(ay); ay.rotation_degrees = Vector3(-55, 40, 0); ay.light_color = Color(.55, .68, 1); ay.light_energy = 0.; ay.sky_mode = DirectionalLight3D.SKY_MODE_LIGHT_ONLY
	var asf := m("c8c8c6", .92, "asfalt.jpg", .28, "asfalt_n.jpg"); var yol := m("8d8e90", .9, "asfalt.jpg", .22, "asfalt_n.jpg"); var bet := m("d8d6d0", .9, "beton.jpg", .22); var cim := m("c4c8b4", 1., "cim.jpg", .16); var bz := m("e8e8e4", .75); var sr := m("e0a91c", .7); var kr := m("b3202a", .6); var mt := m("8b9096", .45); mt.metallic = .8; var mv := m("1d63a6", .5); var ko := m("2b2e33", .6)
	var z := StaticBody3D.new(); var zc := CollisionShape3D.new(); zc.shape = WorldBoundaryShape3D.new(); z.add_child(zc); add_child(z); duz(Vector2(900, 900), Vector3(0, -.03, 0), cim); duz(Vector2(84, 92), Vector3(0, 0, 0), asf)
	# cevre yolu: 220 x 230 dikdortgen, yuvarlak kose yerine genis kavsak
	for q in [[Vector2(9, 210), Vector3(-100, .005, 0)], [Vector2(9, 210), Vector3(100, .005, 0)], [Vector2(209, 9), Vector3(0, .006, -105)], [Vector2(209, 9), Vector3(0, .006, 105)], [Vector2(9, 62), Vector3(0, .004, -75)]]: duz(q[0], q[1], yol)
	for i in range(-16, 17): for x in [-100., 100.]: duz(Vector2(.16, 3), Vector3(x, .02, i * 6.), bz); 
	for i in range(-16, 17): for x in [-105., 105.]: if absf(i * 6.) > 5.: duz(Vector2(3, .16), Vector3(i * 6., .021, x), bz)
	for i in 9: duz(Vector2(.16, 3), Vector3(0, .02, -50 - i * 6.), bz)
	# avlu cizgileri: park yerleri, slalom, dur cizgisi
	for i in 12: duz(Vector2(.12, 6.2), Vector3(-38 + i * 3.8, .012, 40), bz); 
	duz(Vector2(42, .12), Vector3(-17.1, .012, 36.9), bz)
	for x in [-6., 6.]: duz(Vector2(.14, 70), Vector3(x, .012, -8), sr)
	duz(Vector2(8.6, .4), Vector3(0, .014, -43), bz)
	# duvar + tel cit (gorsel 10'daki avlu)
	var tel := StandardMaterial3D.new(); tel.albedo_texture = load("res://doku/tel.png"); tel.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; tel.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC; tel.cull_mode = BaseMaterial3D.CULL_DISABLED; tel.metallic = .7; tel.roughness = .5;
	for q in [[Vector3(-42, 0, -46), Vector3(-6.5, 0, -46)], [Vector3(6.5, 0, -46), Vector3(42, 0, -46)], [Vector3(42, 0, -46), Vector3(42, 0, 46)], [Vector3(-42, 0, 46), Vector3(42, 0, 46)], [Vector3(-42, 0, -46), Vector3(-42, 0, 46)]]:
		var a: Vector3 = q[0]; var b: Vector3 = q[1]; var u := a.distance_to(b); var kok := Node3D.new(); add_child(kok); kok.position = (a + b) / 2.; kok.rotation.y = atan2(-(b - a).z, (b - a).x)
		kutu(Vector3(u, 1.5, .24), Vector3(0, .75, 0), bet, true, kok); kutu(Vector3(u, .10, .34), Vector3(0, 1.55, 0), bet, false, kok); kutu(Vector3(u, .16, .5), Vector3(0, .08, 0), sr, false, kok)
		var t := MeshInstance3D.new(); var pq := QuadMesh.new(); pq.size = Vector2(u, 1.7); t.mesh = pq; var tm := tel.duplicate(); tm.uv1_scale = Vector3(u / .5, 3.4, 1); t.material_override = tm; kok.add_child(t); t.position.y = 2.45
		for i in int(u / 3.) + 1: kutu(Vector3(.07, 1.85, .07), Vector3(-u / 2. + i * 3., 2.5, 0), mt, false, kok)
		kutu(Vector3(u, .05, .05), Vector3(0, 3.3, 0), mt, false, kok)
	for s2 in [-1., 1.]: kutu(Vector3(.9, 3.6, .9), Vector3(s2 * 6.3, 1.8, -46), bet); kutu(Vector3(1.05, .16, 1.05), Vector3(s2 * 6.3, 3.68, -46), mv, false)
	var tab := MeshInstance3D.new(); var tb := BoxMesh.new(); tb.size = Vector3(13.4, 1.25, .25); tab.mesh = tb; tab.material_override = mv; add_child(tab); tab.position = Vector3(0, 5.0, -46)
	for r in [0., PI]: var y := MeshInstance3D.new(); var yq := QuadMesh.new(); yq.size = Vector2(9.6, 1.2); y.mesh = yq; var ym := StandardMaterial3D.new(); ym.albedo_texture = load("res://doku/tabela.png"); ym.roughness = .5; y.material_override = ym; add_child(y); y.position = Vector3(0, 5., -46. + (.13 if r == 0. else -.13)); y.rotation.y = r
	for s2 in [-1., 1.]: kutu(Vector3(.3, 1.3, .3), Vector3(s2 * 6.3, 4.3, -46), mt, false)
	# karakol binasi
	var b0 := Vector3(27, 0, 14); kutu(Vector3(18, 7.2, 34), b0 + Vector3(0, 3.6, 0), m("dedbd2", .9, "beton.jpg", .3)); kutu(Vector3(18.9, .5, 34.9), b0 + Vector3(0, 7.35, 0), mv, false); kutu(Vector3(18.12, .9, 34.12), b0 + Vector3(0, .45, 0), m("6f7276", .9, "beton.jpg", .3), false)
	var cam := m("16222c", .08); cam.metallic_specular = .9
	for i in 8: for k in 2: if not (i in [3, 4] and k == 0): kutu(Vector3(.16, 1.7, 2.3), b0 + Vector3(-9.02, 2.35 + k * 3.1, -14.6 + i * 4.17), bz, false); kutu(Vector3(.2, 1.5, 2.1), b0 + Vector3(-9.02, 2.35 + k * 3.1, -14.6 + i * 4.17), cam, false)
	kutu(Vector3(.3, 3., 4.4), b0 + Vector3(-9., 1.5, 0), cam, false); kutu(Vector3(3.2, .25, 7.), b0 + Vector3(-10.4, 3.35, 0), mv, false); for q in [-3., 3.]: kutu(Vector3(.22, 3.3, .22), b0 + Vector3(-11.7, 1.65, q), bz)
	kutu(Vector3(.12, 11, .12), Vector3(13, 5.5, -30), mt)
	var bay := kutu(Vector3(3., 2., .03), Vector3(14.6, 9.9, -30), kr, false); bay.name = "bayrak"; _ay_yildiz(Vector3(14.35, 9.9, -30))
	# rampa ve kasis
	for q in [[-22., 6.]]:
		var g := 4.4; var r1 := kutu(Vector3(g, .3, 7.), Vector3(q[0], .47, q[1] + 5.4), bet); r1.rotation.x = .19; kutu(Vector3(g, 1.3, 4.), Vector3(q[0], .59, q[1]), bet); var r2 := kutu(Vector3(g, .3, 7.), Vector3(q[0], .47, q[1] - 5.4), bet); r2.rotation.x = -.19
	for i in 3: var k2 := StaticBody3D.new(); var cs := CollisionShape3D.new(); var cy := CylinderShape3D.new(); cy.radius = .55; cy.height = 8.; cs.shape = cy; k2.add_child(cs); var mi := MeshInstance3D.new(); var cm := CylinderMesh.new(); cm.top_radius = .55; cm.bottom_radius = .55; cm.height = 8.; mi.mesh = cm; mi.material_override = sr if i % 2 == 0 else ko; k2.add_child(mi); add_child(k2); k2.rotation.z = PI / 2.; k2.position = Vector3(-34, -.45, -20 + i * 5.)
	# koniler (devrilebilir)
	for i in 8: _koni(Vector3(-15 if i < 6 else -11, 0, -36 + i * 8.5) if i < 6 else Vector3(4 - (i - 6) * 8., 0, -40))
	for i in 3: kutu(Vector3(.75, .85, 2.1), Vector3(9., .42, -38 + i * 2.6), m("c0392b" if i % 2 else "e8e8e4", .6))
	# isik direkleri
	for p in [Vector3(-40, 0, -30), Vector3(-40, 0, 0), Vector3(-40, 0, 30), Vector3(10, 0, 43), Vector3(16, 0, -43)]:
		kutu(Vector3(.16, 8, .16), p + Vector3(0, 4, 0), mt); var yn := Vector3(1.1, 0, 0) if p.x < -20 else Vector3(0, 0, -signf(p.z) * 1.1); kutu(Vector3(.12 + absf(yn.x) * 1.3, .1, .12 + absf(yn.z) * 1.3), p + Vector3(0, 7.9, 0) + yn * .6, mt, false); var lm := m("fff2d8", .5); lm.emission_enabled = true; lm.emission = Color(1, .92, .76); lm.emission_energy_multiplier = 0.; kutu(Vector3(.4, .08, .4), p + Vector3(0, 7.82, 0) + yn * 1.2, lm, false)
		var l := SpotLight3D.new(); add_child(l); l.position = p + Vector3(0, 7.7, 0) + yn * 1.2; l.rotation.x = -PI / 2.; l.spot_range = 22.; l.spot_angle = 62.; l.light_color = Color(1, .88, .70); l.light_energy = 5.; l.visible = false; lambalar.append([l, lm])
	_agaclar(); _daglar(); saat_ayarla(false)
func _ay_yildiz(p: Vector3) -> void:
	for yz in [1., -1.]:
		var b := StandardMaterial3D.new(); b.albedo_color = Color(.95, .95, .95); b.cull_mode = BaseMaterial3D.CULL_DISABLED; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); st.set_normal(Vector3(0, 0, yz)); var R := .5; var r := .4; var n := 40
		for i in n:
			for t in [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]]:
				var a: float = TAU * (i + t[0]) / n; var d := Vector2(cos(a), sin(a)) * R; var ic := Vector2(.125, 0) + Vector2(cos(a), sin(a)) * r; if ic.distance_to(Vector2.ZERO) > R: ic = d
				var q := d if t[1] == 0 else ic; st.add_vertex(Vector3(q.x, q.y, 0))
		var c := Vector2(.52, 0); for i in 10: var a0 := PI + i * PI / 5.; var a1 := a0 + PI / 5.; var r0 := .25 if i % 2 == 0 else .0955; var r1 := .0955 if i % 2 == 0 else .25; st.add_vertex(Vector3(c.x, c.y, 0)); st.add_vertex(Vector3(c.x + cos(a0) * r0, c.y + sin(a0) * r0, 0)); st.add_vertex(Vector3(c.x + cos(a1) * r1, c.y + sin(a1) * r1, 0))
		var mi := MeshInstance3D.new(); mi.mesh = st.commit(); mi.material_override = b; add_child(mi); mi.position = p + Vector3(0, 0, .02 * yz)
func _koni(p: Vector3) -> void:
	var r := RigidBody3D.new(); r.mass = 3.; r.add_to_group("algi"); r.set_meta("ad", "KONİ"); var c := CollisionShape3D.new(); var h := CylinderShape3D.new(); h.radius = .17; h.height = .7; c.shape = h; c.position.y = .36; r.add_child(c); r.center_of_mass_mode = RigidBody3D.CENTER_OF_MASS_MODE_CUSTOM; r.center_of_mass = Vector3(0, .12, 0)
	for q in [[.045, .17, .72, .37, "ff5a14"], [.095, .125, .14, .42, "f2f2ee"], [.075, .092, .08, .56, "f2f2ee"]]: var mi := MeshInstance3D.new(); var cm := CylinderMesh.new(); cm.top_radius = q[0] * 1.02; cm.bottom_radius = q[1] * 1.02; cm.height = q[2]; mi.mesh = cm; mi.position.y = q[3]; mi.material_override = m(q[4], .55); r.add_child(mi)
	var t := MeshInstance3D.new(); var bm := BoxMesh.new(); bm.size = Vector3(.42, .04, .42); t.mesh = bm; t.position.y = .02; t.material_override = m("26272a", .8); r.add_child(t); add_child(r); r.position = p + Vector3(0, .01, 0)
func _agaclar() -> void:
	var g: Node = load("res://model/agac.glb").instantiate(); var yp := StandardMaterial3D.new(); yp.albedo_texture = load("res://doku/yaprak.png"); yp.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR; yp.alpha_scissor_threshold = .45; yp.cull_mode = BaseMaterial3D.CULL_DISABLED; yp.roughness = .85; yp.backlight_enabled = true; yp.backlight = Color(.16, .22, .08); yp.vertex_color_use_as_albedo = true; yp.alpha_antialiasing_mode = BaseMaterial3D.ALPHA_ANTIALIASING_ALPHA_TO_COVERAGE; var kb := m("6b5a48", .95)
	var r := RandomNumberGenerator.new(); r.seed = 11
	for ad in ["agac", "ladin"]:
		var me: Mesh = (g.find_child(ad, true, false) as MeshInstance3D).mesh; for i in me.get_surface_count(): me.surface_set_material(i, yp if me.surface_get_material(i).resource_name == "yaprak" else kb)
		var yer: Array[Vector3] = []
		for i in 13:
			if absf(-40 + i * 6.4) > 9.: yer.append(Vector3(-40 + i * 6.4 + r.randf_range(-1.5, 1.5), 0, -52.5 + r.randf_range(-2., 1.)))
		for i in 12: yer.append(Vector3(-48 + r.randf_range(-3, 1.5), 0, -44 + i * 8. + r.randf_range(-2, 2))); yer.append(Vector3(49 + r.randf_range(-1.5, 3), 0, -44 + i * 8. + r.randf_range(-2, 2)))
		while yer.size() < 260:
			var p := Vector3(r.randf_range(-230, 230), 0, r.randf_range(-230, 230)); var ax := absf(p.x); var az := absf(p.z)
			if (ax < 55 and az < 60) or absf(ax - 100) < 9. or absf(az - 105) < 9. or (ax < 9 and p.z < 0 and p.z > -110): continue
			yer.append(p)
		var mm := MultiMesh.new(); mm.transform_format = MultiMesh.TRANSFORM_3D; mm.use_colors = true; mm.mesh = me; mm.instance_count = yer.size()
		for i in yer.size(): var o := r.randf_range(.75, 1.35); mm.set_instance_transform(i, Transform3D(Basis(Vector3.UP, r.randf() * TAU).scaled(Vector3(o, o * r.randf_range(.9, 1.15), o)), yer[i])); var t := r.randf_range(.8, 1.15); mm.set_instance_color(i, Color(t, t * r.randf_range(.92, 1.05), t * .95))
		var mi := MultiMeshInstance3D.new(); mi.multimesh = mm; add_child(mi)
	g.queue_free()
func _daglar() -> void:
	var gr := FastNoiseLite.new(); gr.frequency = .9; gr.seed = 5; gr.fractal_octaves = 5; var st := SurfaceTool.new(); st.begin(Mesh.PRIMITIVE_TRIANGLES); var N := 240
	for k in 6:
		for i in N:
			var v := []; for q in [[0, 0], [1, 0], [1, 1], [0, 1]]: var a: float = TAU * ((i + q[0]) % N) / N; var kk: int = k + q[1]; var R: float = 330. + kk * 42.; var h: float = maxf(0., (gr.get_noise_3d(cos(a) * 3., sin(a) * 3., kk * .12) * .5 + .5)) * [0., 14., 38., 66., 84., 70., 0.][kk]; v.append(Vector3(cos(a) * R, h - 1., sin(a) * R))
			for q in [0, 1, 2, 0, 2, 3]: st.add_vertex(v[q])
	st.index(); st.generate_normals(); var mi := MeshInstance3D.new(); mi.mesh = st.commit(); mi.material_override = m("8a9a86", 1., "cim.jpg", .02); mi.material_override.cull_mode = BaseMaterial3D.CULL_DISABLED; add_child(mi)
func saat_ayarla(g: bool) -> void:
	gece = g; karanlik = g; gunes.visible = not g; gunes.light_energy = 1.55; gunes.light_color = Color(1, .95, .87); ay.light_energy = .10 if g else 0.; ay.visible = g
	gok.set_shader_parameter("ust", Color(.010, .016, .040) if g else Color("4f82c4")); gok.set_shader_parameter("ufuk", Color(.035, .045, .075) if g else Color("c2d2e2")); gok.set_shader_parameter("yer", Color(.01, .01, .012) if g else Color("6b6b66")); gok.set_shader_parameter("gece", 1. if g else 0.); env.ambient_light_energy = .75 if g else .85; env.fog_light_color = Color(.02, .025, .04) if g else Color("b9c8d6"); env.fog_light_energy = 1.
	for l in lambalar: l[0].visible = g; l[1].emission_energy_multiplier = 5. if g else 0.
