class_name Malzeme
## GLB'deki malzeme adlarini gercek yuzeylere cevirir.
static var bellek := {}
static func doku(ad: String) -> Texture2D: return load("res://doku/%s.png" % ad)
# ad: [renk, metal, puruz, {ek}]
const T := {
	"siyah": ["33353a", .35, .55, "toz", 9.0], "kafes_siyah": ["101114", .5, .45, "", 0.0], "plastik": ["26282b", .0, .52, "toz", 14.0], "kaucuk": ["1d1e20", .0, .82, "toz", 8.0],
	"lastik": ["323335", .0, .86, "toz", 7.0], "lastik_yazi": ["4a4b4e", .0, .7, "", 0.0], "jant": ["2b2d31", .4, .42, "toz", 14.0], "civata": ["8d9096", .9, .34, "", 0.0],
	"celik": ["a3a6aa", .95, .33, "toz", 12.0], "celik_koyu": ["3a3c40", .85, .42, "toz", 10.0], "krom": ["d8dade", 1.0, .12, "", 0.0], "krom_koyu": ["84878c", 1.0, .25, "", 0.0], "halat": ["9a9da1", .9, .42, "toz", 40.0],
	"baklava": ["2a2c2f", .6, .5, "baklava", 5.0], "ic_siyah": ["16171a", .0, .75, "toz", 10.0], "ic_plastik": ["2b2d31", .0, .58, "deri", 11.0], "ic_gri": ["4a4d52", .25, .55, "toz", 8.0], "ic_gri2": ["3c3f44", .2, .6, "toz", 8.0],
	"tavan": ["55585d", .0, .95, "kumas", 12.0], "paspas": ["212326", .0, .92, "toz", 6.0], "kumas": ["3b3d42", .0, .92, "kumas", 9.0], "deri": ["26282b", .0, .5, "deri", 13.0], "haki": ["6d6243", .0, .95, "kumas", 9.0],
	"kayis": ["303236", .0, .8, "kumas", 26.0], "dikis": ["6b6e74", .0, .8, "", 0.0], "fuga": ["050607", .0, .8, "", 0.0], "logo": ["d9dce0", .6, .3, "", 0.0], "etiket": ["d6cfae", .0, .6, "", 0.0], "sari": ["d9a514", .0, .45, "", 0.0],
	"kirmizi": ["b3141a", .0, .32, "", 0.0], "kablo_kirmizi": ["a51016", .0, .42, "", 0.0], "dugme_turuncu": ["ff7a14", .0, .4, "e", 1.6], "dugme_kirmizi": ["ff2a1a", .0, .4, "e", 1.6], "led_yesil": ["2cff62", .0, .4, "e", 3.0], "led_kirmizi": ["ff2a20", .0, .4, "e", 3.0], "led_ibre": ["ff4a1c", .0, .4, "e", 2.0], "isik_halka": ["35a7ff", .0, .4, "e", 1.8],
	"alt_siyah": ["232427", .2, .8, "toz", 5.0], "alt_metal": ["45474b", .55, .58, "toz", 6.0], "alt_plastik": ["1a1b1d", .0, .6, "toz", 6.0], "dokum": ["343639", .7, .55, "toz", 9.0], "aluminyum": ["a9abae", .9, .42, "toz", 9.0], "egzoz": ["6e5a4e", .85, .5, "toz", 9.0], "susturucu": ["8e8f8f", .85, .48, "toz", 5.0], "radyator": ["1d1f21", .7, .5, "radyator", 6.0], "depo": ["d6d8d2", .0, .5, "", 0.0], "reflektor": ["4a4d52", 1.0, .24, "", 0.0], "ayna": ["f2f4f6", 1.0, .02, "", 0.0]}
const ISIK := {"isik_kisa": "fff3dc", "isik_uzun": "f4f8ff", "isik_sis": "fff0cc", "isik_projektor_on": "f6f9ff", "isik_projektor_arka": "f6f9ff", "isik_sinyal_sol": "ff8a10", "isik_sinyal_sag": "ff8a10", "isik_fren": "ff1a10", "isik_geri": "f6f8ff", "isik_ic": "fff6e6", "isik_ic_kirmizi": "ff2010",
	"isik_tepe_k1": "ff1208", "isik_tepe_k2": "ff1208", "isik_tepe_m1": "1238ff", "isik_tepe_m2": "1238ff"}
static func al(ad: String) -> Material:
	if bellek.has(ad): return bellek[ad]
	var m: Material
	if ad.begins_with("boya"):
		var s := ShaderMaterial.new(); s.shader = load("res://efekt/boya.gdshader"); s.set_shader_parameter("dalga", doku("boya_n")); s.set_shader_parameter("kir", doku("kir"))
		if ad != "boya": s.set_shader_parameter("resim", doku(ad)); s.set_shader_parameter("resimli", true); s.set_shader_parameter("ic_yon", {"boya_sol": Vector3.RIGHT, "boya_sag": Vector3.LEFT, "boya_arka": Vector3.FORWARD, "boya_kaput": Vector3.DOWN}.get(ad, Vector3.ZERO))
		m = s
	else:
		var s := StandardMaterial3D.new(); m = s
		if T.has(ad):
			var t: Array = T[ad]; s.albedo_color = Color(t[0]); s.metallic = t[1]; s.roughness = t[2]
			if t[3] == "e": s.emission_enabled = true; s.emission = Color(t[0]); s.emission_energy_multiplier = t[4]
			elif t[3] != "":
				s.normal_enabled = true; s.normal_texture = doku(t[3] + "_n"); s.uv1_scale = Vector3.ONE * float(t[4]); s.normal_scale = (.6 if t[3] != "toz" else .16) if ad != "tavan" else .15
				if t[3] == "kumas": s.albedo_texture = doku("kumas_a")
				if t[3] == "toz": s.roughness_texture = doku("toz_r"); s.roughness_texture_channel = BaseMaterial3D.TEXTURE_CHANNEL_RED; s.roughness = minf(1., t[2] * 1.25)
				if t[3] == "baklava": s.roughness_texture = doku("baklava_r"); s.roughness = .8
			if ad == "lastik": s.normal_scale = .3
		elif ISIK.has(ad):
			var c := Color(ISIK[ad]); var renkli: bool = c.s > .5
			s.albedo_color = Color(c.r * .55, c.g * .45, c.b * .45) if renkli else (Color(.30, .31, .33) if ad in ["isik_kisa", "isik_uzun", "isik_sis", "isik_projektor_on", "isik_projektor_arka"] else Color(.8, .82, .85)); s.roughness = .22; s.emission_enabled = true; s.emission = c; s.emission_energy_multiplier = 0.
			if ad in ["isik_fren", "isik_geri", "isik_sinyal_sol", "isik_sinyal_sag"]: s.normal_enabled = true; s.normal_texture = doku("far_n"); s.normal_scale = .6
		elif ad.begins_with("ekran_") or ad in ["tuslar", "arma"]:
			if ad == "ekran_lcd": s.albedo_color = Color.BLACK
			else:
				s.albedo_texture = doku(ad); s.roughness = .35
				if ad != "arma": s.emission_enabled = true; s.emission_texture = doku(ad); s.emission_energy_multiplier = .55 if ad == "tuslar" else .9; s.albedo_color = Color(.35, .35, .35)
		elif ad == "cam_zirhli": s.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; s.albedo_color = Color(.055, .085, .08, .72); s.roughness = .06; s.metallic_specular = .8
		elif ad == "cam_on": s.albedo_color = Color(.018, .028, .028); s.roughness = .07; s.metallic_specular = .9; s.clearcoat_enabled = true
		elif ad == "far_cam": s.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; s.albedo_color = Color(.85, .9, .95, .16); s.roughness = .05; s.normal_enabled = true; s.normal_texture = doku("far_n"); s.normal_scale = .35; s.metallic_specular = .8
		elif ad == "cam_mavi": s.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; s.albedo_color = Color(.03, .10, .75, .45); s.roughness = .08
		elif ad == "cam_kirmizi": s.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA; s.albedo_color = Color(.75, .03, .03, .45); s.roughness = .08
		elif ad.begins_with("ayna_"): s.metallic = 1.; s.roughness = .03; s.albedo_color = Color(.95, .96, .97)
		else: push_warning("malzeme yok: " + ad); s.albedo_color = Color.MAGENTA
	m.resource_name = ad; bellek[ad] = m; return m
static func giydir(n: Node) -> void:
	for c in n.find_children("*", "MeshInstance3D", true, false):
		for i in c.mesh.get_surface_count():
			var o: Material = c.mesh.surface_get_material(i)
			if o: c.set_surface_override_material(i, al(o.resource_name))
