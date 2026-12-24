extends Node3D
## Referans karsilastirma cekimleri: godot -s yerine sahne; -- cek=yan,on klasor=...
var ACI := {
	"yan": [Vector3(-13.2, 1.516, .05), Vector3(0, 1.516, .05), 18.4], "on": [Vector3(0, 1.75, -9.6), Vector3(0, 1.42, 0), 22.5], "arka": [Vector3(0, 1.85, 11.2), Vector3(0, 1.42, 0), 20.5],
	"arkacapraz": [Vector3(-7.6, 2.0, 9.6), Vector3(-.05, 1.38, .1), 18.5], "ust": [Vector3(.0, 14., .35), Vector3(0, 0, .35), 20.], "alt": [Vector3(0, -12., .0), Vector3(0, 0, 0), 21.], "oncapraz": [Vector3(-8.2, 2.1, -8.6), Vector3(0, 1.36, .15), 18.5],
	"kabin": [Vector3(.0, 2.02, .22), Vector3(.0, 1.60, -.7), 66.], "arkakoltuk": [Vector3(0, 1.94, -.45), Vector3(0, 1.66, 1.), 66.], "teker": [Vector3(-3.6, .8, -2.6), Vector3(-1.2, .62, -1.7), 24.], "yakinon": [Vector3(-1.8, 1.5, -5.4), Vector3(-.2, 1.1, -2.6), 32.], "motor": [Vector3(-1.9, 2.75, -4.0), Vector3(0, 1.3, -1.9), 30.], "yakinyan": [Vector3(-3.6, 1.75, -.9), Vector3(-1.2, 1.55, -.2), 34.]}
func _ready() -> void:
	var a := {}
	for s in OS.get_cmdline_user_args(): var p := s.split("="); a[p[0]] = p[1] if p.size() > 1 else ""
	get_window().size = Vector2i(1344, 756)
	var arac := Node3D.new(); add_child(arac)
	for m in ["govde", "alt", "ic"]: arac.add_child(load("res://model/%s.glb" % m).instantiate())
	Malzeme.giydir(arac)
	var tk: PackedScene = load("res://model/teker.glb")
	for p in [[-1.14, -1.784], [1.14, -1.784], [-1.14, 1.789], [1.14, 1.789]]:
		var t: Node3D = tk.instantiate(); Malzeme.giydir(t); add_child(t); t.position = Vector3(p[0], .55, p[1]); t.rotation = Vector3(.3 * p[1], PI if p[0] > 0 else 0., 0)
	var y: Node3D = arac.find_child("stepne_yer", true, false); var st: Node3D = tk.instantiate(); Malzeme.giydir(st); y.add_child(st); st.rotation.y = PI / 2.; st.scale = Vector3.ONE * .88
	var e := Environment.new(); var w := WorldEnvironment.new(); w.environment = e; add_child(w)
	var sky := Sky.new(); var ps := ProceduralSkyMaterial.new(); ps.sky_top_color = Color(.80, .83, .87); ps.sky_horizon_color = Color(.93, .95, .98); ps.ground_bottom_color = Color(.42, .42, .42); ps.ground_horizon_color = Color(.85, .85, .85); ps.sun_angle_max = 8.; sky.sky_material = ps
	e.sky = sky; e.background_mode = Environment.BG_COLOR; e.background_color = Color.WHITE; e.ambient_light_source = Environment.AMBIENT_SOURCE_SKY; e.reflected_light_source = Environment.REFLECTION_SOURCE_SKY; e.ambient_light_energy = .9; e.tonemap_mode = Environment.TONE_MAPPER_FILMIC; e.tonemap_white = 1.6; e.tonemap_exposure = .82; e.ssao_enabled = true; e.ssao_light_affect = .5; e.ssao_intensity = 3.6; e.ssao_radius = .24; e.ssao_detail = 1.; e.ssil_enabled = true
	var g := DirectionalLight3D.new(); g.rotation_degrees = Vector3(-52, -38, 0); g.light_energy = 1.7; g.shadow_enabled = true; g.directional_shadow_max_distance = 30.; g.light_angular_distance = 1.; add_child(g)
	var z := MeshInstance3D.new(); var pm := PlaneMesh.new(); pm.size = Vector2(60, 60); z.mesh = pm; var zm := StandardMaterial3D.new(); zm.albedo_color = Color(.93, .93, .93); z.material_override = zm; add_child(z)
	for q in [[-.45, 2.2, .58], [.45, 2.2, .58], [0, 2.2, -.25]]: var o := OmniLight3D.new(); o.position = Vector3(q[0], q[1], q[2]); o.light_energy = .9; o.omni_range = 2.6; o.shadow_enabled = true; add_child(o); o.add_to_group("ic")
	var k := Camera3D.new(); add_child(k); k.near = .02; k.current = true
	for ad in (a.get("cek", "yan") as String).split(","):
		var acik := ad.ends_with("+"); var n := ad.trim_suffix("+"); var v: Array = ACI[n]
		for d in [["kapi_on_sol", -1.], ["kapi_orta_sol", -1.], ["kapi_on_sag", 1.], ["kapi_orta_sag", 1.], ["kapi_arka_sol", -1.7], ["kapi_arka_sag", 1.7]]: arac.find_child(d[0], true, false).rotation.y = d[1] * 1.15 if acik else 0.
		arac.find_child("kaput", true, false).rotation.x = .62 if acik else 0.
		var L: Array = get_tree().get_nodes_in_group("ic")
		for q in L: q.visible = n in ["kabin", "arkakoltuk"]
		k.position = v[0]; k.look_at(v[1], Vector3.FORWARD if n in ["ust", "alt"] else Vector3.UP); k.fov = v[2]; z.visible = n != "alt"; g.rotation_degrees = Vector3(40, 30, 0) if n == "alt" else (Vector3(-50, 150, 0) if n == "arka" else Vector3(-52, -38, 0))
		e.background_color = Color.WHITE; k.keep_aspect = Camera3D.KEEP_HEIGHT
		if n in ["ust", "alt"]: k.fov = 26.
		for i in 12: await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s/%s.png" % [a.get("klasor", "."), ad.replace("+", "_acik")])
	get_tree().quit()
