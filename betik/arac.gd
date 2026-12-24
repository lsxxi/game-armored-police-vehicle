class_name Arac
extends VehicleBody3D
## Jandarma zirhli araci: surus, kapilar, isiklar, silecekler, LCD on ekran.
signal bildirim(metin: String)
const KAPILAR := {"on_sol": ["kapi_on_sol", "y", -1.15], "on_sag": ["kapi_on_sag", "y", 1.15], "orta_sol": ["kapi_orta_sol", "y", -1.15], "orta_sag": ["kapi_orta_sag", "y", 1.15], "arka_sol": ["kapi_arka_sol", "y", -1.95], "arka_sag": ["kapi_arka_sag", "y", 1.95], "kaput": ["kaput", "x", .62]}
const KAPI_ADI := {"on_sol": "Sol ön kapı", "on_sag": "Sağ ön kapı", "orta_sol": "Sol orta kapı", "orta_sag": "Sağ orta kapı", "arka_sol": "Sol arka kapı", "arka_sag": "Sağ arka kapı", "kaput": "Kaput"}
const DURUM_ADI := {"park": "Park ışığı", "kisa": "Kısa far", "uzun": "Uzun far", "sis": "Sis farı", "tepe": "Tepe lambası", "projektor_on": "Ön projektörler", "projektor_arka": "Arka projektörler", "ic": "İç aydınlatma", "dortlu": "Dörtlü flaşör"}
const VITES := [0., 5.2, 3.2, 2.05, 1.42, 1.0, .74]
const SIL_ACI := [84., 84., -78., -78.]
const TX := 1.14
var model := Node3D.new()
var dugum := {}; var hedef := {}; var oran := {}
var isik := {}; var mal := {}
var durum := {"park": false, "kisa": false, "uzun": false, "sis": false, "tepe": false, "projektor_on": false, "projektor_arka": false, "ic": false, "dortlu": false}
var sinyal := 0            # -1 sol, 1 sag
var silecek := 0           # 0 kapali, 1 yavas, 2 hizli
var siren := 0             # 0 kapali, 1 wail, 2 yelp
var lcd_kip := 0; var lcd_360 := false
var gaz := 0.; var fren := 0.; var direksiyon := 0.; var el_freni := false; var korna := false
var hiz := 0.              # km/sa, ileri +
var devir := 750.; var vites := 1; var vites_bekle := 0.
var saat := 0.; var sil_faz := 0.; var tekerler: Array[VehicleWheel3D] = []
var ses := {}; var lcd_vp: SubViewport; var hud_vp: SubViewport; var hud: Control; var lcd_mat: ShaderMaterial; var yan_vp := {}; var ayna_vp := {}
var icerde := false: set = _icerde
var n_cam := Vector3(0, .6206, -.7841)   # on cam normali (silecek donme ekseni)
func _ready() -> void:
	add_child(model); n_cam = Vector3(0, .4678, -.5911).normalized()
	for m in ["govde", "alt", "ic"]: model.add_child(load("res://model/%s.glb" % m).instantiate())
	Malzeme.giydir(model)
	for a in KAPILAR: dugum[a] = model.find_child(KAPILAR[a][0], true, false); hedef[a] = 0.; oran[a] = 0.
	for a in ["silecek_1", "silecek_2", "silecek_3", "silecek_4", "direksiyon", "ibre_hiz", "ibre_devir", "on_kol_sol", "on_kol_sag", "arka_dingil", "yay_on_sol", "yay_on_sag", "yay_arka_sol", "yay_arka_sag", "stepne_yer", "lcd_ekran"]: dugum[a] = model.find_child(a, true, false); assert(dugum[a] != null, a)
	for a in Malzeme.ISIK: mal[a] = Malzeme.al(a)
	mass = 7800.; center_of_mass_mode = CENTER_OF_MASS_MODE_CUSTOM; center_of_mass = Vector3(0, .72, .02); can_sleep = false; continuous_cd = true
	for k in [[Vector3(2.4, .95, 5.3), Vector3(0, 1.28, .08)], [Vector3(2.1, .72, 3.2), Vector3(0, 2.08, 1.02)], [Vector3(1.2, .4, .5), Vector3(0, .9, -2.7)]]:
		var c := CollisionShape3D.new(); var b := BoxShape3D.new(); b.size = k[0]; c.shape = b; c.position = k[1]; add_child(c)
	var tk: PackedScene = load("res://model/teker.glb")
	for p in [[-TX, -1.784], [TX, -1.784], [-TX, 1.789], [TX, 1.789]]:
		var w := VehicleWheel3D.new(); w.position = Vector3(p[0], .7455, p[1]); w.wheel_radius = .55; w.wheel_rest_length = .25; w.suspension_travel = .22; w.suspension_stiffness = 45.; w.damping_compression = 3.6; w.damping_relaxation = 5.2; w.suspension_max_force = 90000.; w.wheel_friction_slip = 2.6; w.wheel_roll_influence = .12
		w.use_as_steering = p[1] < 0; w.use_as_traction = true; add_child(w); tekerler.append(w)
		var t: Node3D = tk.instantiate(); Malzeme.giydir(t); t.rotation.y = PI if p[0] > 0 else 0.; w.add_child(t)
	var st: Node3D = tk.instantiate(); Malzeme.giydir(st); dugum.stepne_yer.add_child(st); st.rotation.y = PI / 2.; st.scale = Vector3.ONE * .88
	_isiklar(); _sesler(); _lcd(); _aynalar()
	# ic mekan 2. katmanda: tepe lambasi ve dis lambalar kabini boyamaz
	for g in dugum.direksiyon.owner.find_children("*", "GeometryInstance3D", true, false): g.layers = 2
	for ad in isik: if ad not in ["isik_ic", "ekran_isik"]: for l in isik[ad]: l.light_cull_mask = 1
	for a in dugum: if dugum[a]: dugum[a].set_meta("ilk", dugum[a].transform)
# ------------------------------------------------ isiklar
func _spot(ad: String, p: Vector3, yon: Vector3, renk: Color, guc: float, menzil: float, aci: float, golge := false) -> void:
	var l := SpotLight3D.new(); add_child(l); l.position = p; l.basis = Basis.looking_at(yon, Vector3.UP); l.light_color = renk; l.spot_range = menzil; l.spot_angle = aci; l.spot_attenuation = .7; l.light_energy = 0.; l.shadow_enabled = golge; l.shadow_bias = .06; l.set_meta("guc", guc); l.visible = false; l.light_volumetric_fog_energy = 1.4
	if not isik.has(ad): isik[ad] = []
	isik[ad].append(l)
func _omni(ad: String, p: Vector3, renk: Color, guc: float, menzil: float, golge := false) -> void:
	var l := OmniLight3D.new(); add_child(l); l.position = p; l.light_color = renk; l.omni_range = menzil; l.light_energy = 0.; l.shadow_enabled = golge; l.set_meta("guc", guc); l.visible = false
	if not isik.has(ad): isik[ad] = []
	isik[ad].append(l)
func _isiklar() -> void:
	for s in [-1., 1.]:
		_spot("isik_kisa", Vector3(s * .98, 1.41, -2.62), Vector3(s * .04, -.10, -1), Color(1, .95, .86), 9., 48., 34., true)
		_spot("isik_uzun", Vector3(s * .76, 1.41, -2.72), Vector3(0, -.025, -1), Color(.95, .97, 1), 16., 110., 20.)
		_spot("isik_sis", Vector3(s * .88, .94, -2.76), Vector3(s * .22, -.22, -1), Color(1, .94, .78), 5., 24., 52.)
		_spot("isik_projektor_on", Vector3(s * .73, 2.62, -.55), Vector3(s * .10, -.13, -1), Color(.95, .97, 1), 11., 70., 32.)
		_spot("isik_projektor_arka", Vector3(s * .83, 2.62, 2.56), Vector3(s * .10, -.28, 1), Color(.95, .97, 1), 8., 40., 40.)
		_spot("isik_geri", Vector3(s * 1.13, 1.24, 2.86), Vector3(0, -.35, 1), Color(1, 1, 1), 2.5, 14., 50.)
		_omni("isik_fren", Vector3(s * 1.13, 1.42, 3.22), Color(1, .08, .04), 1.0, 2.6)
		_omni("sinyal_on" + ("_sag" if s > 0 else "_sol"), Vector3(s * 1.15, 1.18, -2.8), Color(1, .5, .06), .9, 4.); _omni("sinyal_arka" + ("_sag" if s > 0 else "_sol"), Vector3(s * 1.13, 1.6, 2.98), Color(1, .5, .06), .9, 4.)
		_omni("tepe_" + ("m" if s > 0 else "k"), Vector3(s * .33, 3.02, -.08), Color(.05, .16, 1) if s > 0 else Color(1, .05, .03), 2.6, 14., true)
	for p in [Vector3(-.45, 2.2, .6), Vector3(.45, 2.2, .6), Vector3(0, 2.22, -.22), Vector3(0, 2.15, 1.9)]: _omni("isik_ic", p, Color(1, .96, .90), .8, 2.6, true)
	_omni("ekran_isik", Vector3(0, 2.02, -.30), Color(.90, .95, 1), .9, 2.6); _omni("ekran_isik", Vector3(0, 1.95, .62), Color(1, .97, .92), .6, 2.4)
func yak(ad: String, on: bool, guc := 5.) -> void:
	if mal.has(ad): mal[ad].emission_energy_multiplier = guc if on else 0.
	for l in isik.get(ad, []): l.visible = on; l.light_energy = l.get_meta("guc") if on else 0.
func _isik_guncelle() -> void:
	var fl := fmod(saat, .72) < .38; var sl: bool = fl and (sinyal < 0 or durum.dortlu); var sg: bool = fl and (sinyal > 0 or durum.dortlu)
	yak("isik_kisa", durum.kisa, 7.); yak("isik_uzun", durum.uzun, 9.); yak("isik_sis", durum.sis, 5.); yak("isik_projektor_on", durum.projektor_on, 8.); yak("isik_projektor_arka", durum.projektor_arka, 8.)
	if durum.park and not durum.kisa: mal.isik_kisa.emission_energy_multiplier = .8
	yak("isik_sinyal_sol", sl, 5.); yak("isik_sinyal_sag", sg, 5.)
	for u in ["on", "arka"]: yak("sinyal_%s_sol" % u, sl); yak("sinyal_%s_sag" % u, sg)
	var fr := fren > .05 or el_freni; yak("isik_fren", fr, 6.)
	if not fr and (durum.park or durum.kisa): mal.isik_fren.emission_energy_multiplier = 1.1
	yak("isik_geri", vites < 0, 5.); yak("isik_ic", durum.ic, 4.); mal.isik_ic_kirmizi.emission_energy_multiplier = 2. if durum.ic else 0.
	var f := fmod(saat, .9); var k: bool = durum.tepe and f < .45 and fmod(f, .15) < .085; var m: bool = durum.tepe and f >= .45 and fmod(f, .15) < .085
	for i in ["1", "2"]: mal["isik_tepe_k" + i].emission_energy_multiplier = 11. if k else (1.2 if durum.tepe else .0); mal["isik_tepe_m" + i].emission_energy_multiplier = 14. if m else (1.4 if durum.tepe else .0)
	yak("tepe_k", k); yak("tepe_m", m)
	if not Dunya.karanlik: for l in isik.tepe_k + isik.tepe_m: l.light_energy *= .3
	yak("ekran_isik", icerde)
	if ses.has("tik") and (sinyal != 0 or durum.dortlu) and fl != get_meta("fl", false): ses.tik.pitch_scale = 1. if fl else .82; ses.tik.play()
	set_meta("fl", fl)
# ------------------------------------------------ sesler
func _sesler() -> void:
	for a in ["motor", "yol", "korna", "siren_wail", "siren_yelp", "tik", "kapi", "silecek", "geri"]:
		var w: AudioStreamWAV = load("res://ses/%s.wav" % a).duplicate(); var o := AudioStreamPlayer3D.new(); add_child(o); o.position = Vector3(0, 1.4, -1.6 if a in ["motor", "korna"] else 0.)
		if a not in ["tik", "kapi", "silecek"]: w.loop_mode = AudioStreamWAV.LOOP_FORWARD; w.loop_end = w.data.size() / 2
		o.stream = w; o.unit_size = 9.; o.max_db = 0.; o.volume_db = {"motor": -9., "yol": -40., "korna": -4., "siren_wail": -7., "siren_yelp": -7., "tik": -20., "kapi": -6., "silecek": -20., "geri": -16.}[a]; ses[a] = o
	ses.motor.play(); ses.yol.play()
func _cal(ad: String, on: bool) -> void:
	if on and not ses[ad].playing: ses[ad].play()
	elif not on and ses[ad].playing: ses[ad].stop()
# ------------------------------------------------ LCD ve aynalar
func _vp(b: Vector2i, p: Vector3, yon: Vector3, fov: float) -> SubViewport:
	var v := SubViewport.new(); v.size = b; v.render_target_update_mode = SubViewport.UPDATE_DISABLED; v.msaa_3d = Viewport.MSAA_2X; add_child(v)
	var k := Camera3D.new(); k.fov = fov; k.near = .08; k.far = 600.; k.name = "k"; v.add_child(k); k.current = true; k.set_meta("yer", Transform3D(Basis.looking_at(yon, Vector3.UP), p)); return v
func _lcd() -> void:
	lcd_vp = _vp(Vector2i(1536, 320), Vector3(0, 1.98, -2.35), Vector3(0, -.075, -1), 28.)
	for q in [["sol", Vector3(-1.45, 1.75, -.55), Vector3(-1, -.12, .25)], ["sag", Vector3(1.45, 1.75, -.55), Vector3(1, -.12, .25)], ["arka", Vector3(0, 2.30, 2.80), Vector3(0, -.22, 1)]]: yan_vp[q[0]] = _vp(Vector2i(448, 288), q[1], q[2], 62.)
	hud_vp = SubViewport.new(); hud_vp.size = Vector2i(1536, 320); hud_vp.transparent_bg = true; hud_vp.disable_3d = true; hud_vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; add_child(hud_vp)
	hud = LcdArayuz.new(); hud.arac = self; hud.size = Vector2(1536, 320); hud_vp.add_child(hud)
	lcd_mat = ShaderMaterial.new(); lcd_mat.shader = load("res://efekt/lcd.gdshader"); lcd_mat.set_shader_parameter("goruntu", lcd_vp.get_texture()); lcd_mat.set_shader_parameter("arayuz", hud_vp.get_texture()); (dugum.lcd_ekran as MeshInstance3D).set_surface_override_material(0, lcd_mat)
func _aynalar() -> void:
	for s in [["sol", -1.], ["sag", 1.]]:
		var v := _vp(Vector2i(224, 384), Vector3(s[1] * 1.42, 1.90, -.58), Vector3(s[1] * .16, -.05, 1), 30.); ayna_vp[s[0]] = v
		var m := ShaderMaterial.new(); m.shader = load("res://efekt/ayna.gdshader"); m.set_shader_parameter("g", v.get_texture()); v.set_meta("mal", m)
		var k: MeshInstance3D = dugum["on_" + s[0]]; for i in k.mesh.get_surface_count(): if k.mesh.surface_get_material(i).resource_name == "ayna_" + s[0]: v.set_meta("yuz", [k, i, k.get_surface_override_material(i)])
func _icerde(d: bool) -> void:
	icerde = d; if not lcd_vp: return
	var o := SubViewport.UPDATE_ALWAYS if d else SubViewport.UPDATE_DISABLED
	lcd_vp.render_target_update_mode = o; hud_vp.render_target_update_mode = o
	for s in ayna_vp: var v: SubViewport = ayna_vp[s]; v.render_target_update_mode = o; var y: Array = v.get_meta("yuz"); y[0].set_surface_override_material(y[1], v.get_meta("mal") if d else y[2])
	if not d: for s in yan_vp: yan_vp[s].render_target_update_mode = SubViewport.UPDATE_DISABLED
# ------------------------------------------------ kumanda
func kapi(ad: String, ac = null) -> void:
	var y: bool = hedef[ad] < .5 if ac == null else ac
	if y and absf(hiz) > 8.: bildirim.emit("Araç hareket hâlinde, kapı açılmaz"); return
	hedef[ad] = 1. if y else 0.; bildirim.emit(KAPI_ADI[ad] + (" açılıyor" if y else " kapanıyor"))
	if y: ses.kapi.pitch_scale = 1.25; ses.kapi.play()
func kapilar(l: Array) -> void:
	var y := false
	for a in l: if hedef[a] < .5: y = true
	for a in l: kapi(a, y)
func degistir(ad: String) -> void: durum[ad] = not durum[ad]; bildirim.emit(DURUM_ADI[ad] + (" açık" if durum[ad] else " kapalı"))
func komut(k: String) -> void:
	match k:
		"far":
			if durum.kisa: durum.kisa = false; durum.uzun = false; durum.park = false; bildirim.emit("Farlar kapalı")
			elif durum.park: durum.kisa = true; bildirim.emit("Kısa far açık")
			else: durum.park = true; bildirim.emit("Park ışığı açık")
		"sol": sinyal = 0 if sinyal < 0 else -1; bildirim.emit("Sol sinyal" + (" açık" if sinyal else " kapalı"))
		"sag": sinyal = 0 if sinyal > 0 else 1; bildirim.emit("Sağ sinyal" + (" açık" if sinyal else " kapalı"))
		"silecek": silecek = (silecek + 1) % 3; bildirim.emit("Silecek: " + ["kapalı", "yavaş", "hızlı"][silecek])
		"siren": siren = (siren + 1) % 3; bildirim.emit("Siren: " + ["kapalı", "wail", "yelp"][siren])
		"wail": siren = 0 if siren == 1 else 1; bildirim.emit("Siren: " + ["kapalı", "wail", "yelp"][siren])
		"yelp": siren = 0 if siren == 2 else 2; bildirim.emit("Siren: " + ["kapalı", "wail", "yelp"][siren])
		"lcd": lcd_kip = (lcd_kip + 1) % 3; bildirim.emit("Ekran: " + ["gündüz", "gece görüşü", "termal"][lcd_kip])
		"360": lcd_360 = not lcd_360; bildirim.emit("Çevre kameraları " + ("açık" if lcd_360 else "kapalı"))
		"on_kapilar": kapilar(["on_sol", "on_sag"])
		"orta_kapilar": kapilar(["orta_sol", "orta_sag"])
		"sol_kapilar": kapilar(["on_sol", "orta_sol"])
		"sag_kapilar": kapilar(["on_sag", "orta_sag"])
		"arka_kapilar": kapilar(["arka_sol", "arka_sag"])
		"tum": kapilar(KAPILAR.keys())
		"korna": korna_kisa = .35
		_:
			if durum.has(k): degistir(k)
			elif hedef.has(k): kapi(k)
var korna_kisa := 0.
func _physics_process(d: float) -> void:
	saat += d; var ileri := -global_basis.z; hiz = linear_velocity.dot(ileri) * 3.6; var h := absf(hiz)
	# vites
	vites_bekle -= d
	if gaz < -.05 and hiz < 3.: vites = -1
	elif gaz > .05 and hiz > -3. and vites < 1: vites = 1
	var tek := hiz / 3.6 / .55; var top: float = (4.6 if vites < 0 else VITES[vites]) * 3.4
	var hd: float = absf(tek) * top * 60. / TAU; devir = lerpf(devir, clampf(maxf(hd, 750. + absf(gaz) * 700.), 700., 2700.), 1. - exp(-d * 7.))
	if vites > 0 and vites_bekle <= 0.:
		if hd > 2250. and vites < 6: vites += 1; vites_bekle = .55
		elif hd < 1050. and vites > 1: vites -= 1; vites_bekle = .55
	var kuvvet := 0.; fren = 0.
	if vites < 0:
		if gaz < 0.: kuvvet = gaz * 26000. * clampf(1. - h / 22., 0., 1.)
		elif gaz > .05: fren = gaz
	else:
		if gaz > 0.: kuvvet = gaz * minf(46000., 300000. / maxf(h / 3.6, 1.)) * (.35 if vites_bekle > .3 else 1.) * clampf((112. - h) / 8., 0., 1.)
		elif gaz < -.05: fren = -gaz
	engine_force = -kuvvet / 4. * YON; brake = fren * 260. + (6. if absf(gaz) < .05 else .6)
	for i in 4: tekerler[i].brake = brake + (520. if el_freni and i > 1 else 0.); tekerler[i].wheel_friction_slip = 1.5 if el_freni and i > 1 else 2.6
	var az := lerpf(.60, .10, clampf(h / 85., 0., 1.)); steering = move_toward(steering, -direksiyon * az, d * lerpf(1.1, .45, clampf(h / 70., 0., 1.)))
	apply_central_force(-linear_velocity * linear_velocity.length() * 3.2)
const YON := 1.
func _process(d: float) -> void:
	_isik_guncelle(); korna_kisa -= d
	for a in KAPILAR:
		var o: float = oran[a]; oran[a] = move_toward(o, hedef[a], d * (.75 if a == "kaput" else .95))
		if o > 0. and oran[a] == 0.: ses.kapi.pitch_scale = .9; ses.kapi.play()
		var e := smoothstep(0., 1., oran[a]); var n: Node3D = dugum[a]; var i: Transform3D = n.get_meta("ilk"); n.transform = Transform3D(i.basis * Basis(Vector3.UP if KAPILAR[a][1] == "y" else Vector3.RIGHT, KAPILAR[a][2] * e), i.origin)
	# silecek
	if silecek > 0 or fmod(sil_faz, 1.) > .01:
		var once := sil_faz; sil_faz += d * (.62 if silecek < 2 else 1.15)
		if silecek == 0 and floorf(sil_faz) > floorf(once): sil_faz = 0.
		if floorf(sil_faz * 2.) != floorf(once * 2.): ses.silecek.play()
	var s := .5 - .5 * cos(fmod(sil_faz, 1.) * TAU)
	for i in 4: var n: Node3D = dugum["silecek_%d" % (i + 1)]; var t: Transform3D = n.get_meta("ilk"); n.transform = Transform3D(Basis(n_cam, deg_to_rad(SIL_ACI[i]) * s * -1. * SIL_YON), t.origin)
	# gostergeler, direksiyon
	var dn: Node3D = dugum.direksiyon; dn.basis = Basis(Vector3(0, sin(deg_to_rad(24.)), cos(deg_to_rad(24.))), steering * 5.5)
	var gn := Vector3(0, .3048, .9524); dugum.ibre_hiz.basis = Basis(gn, deg_to_rad(135. - 270. * clampf(absf(hiz) / 140., 0., 1.))); dugum.ibre_devir.basis = Basis(gn, deg_to_rad(135. - 270. * clampf(devir / 3000., 0., 1.)))
	# aks ve yaylar tekerlegi izler
	var y := []; for w in tekerler: y.append(clampf(w.position.y - .55, -.16, .16))
	dugum.on_kol_sol.basis = Basis(Vector3.BACK, -atan(y[0] / .84)); dugum.on_kol_sag.basis = Basis(Vector3.BACK, atan(y[1] / .84))
	var ad: Transform3D = dugum.arka_dingil.get_meta("ilk"); dugum.arka_dingil.transform = Transform3D(Basis(Vector3.BACK, atan((y[3] - y[2]) / (TX * 2.))), ad.origin + Vector3(0, (y[2] + y[3]) * .5, 0))
	for k in [["yay_on_sol", y[0] * .36, .41], ["yay_on_sag", y[1] * .36, .41], ["yay_arka_sol", y[2], .38], ["yay_arka_sag", y[3], .38]]: dugum[k[0]].scale = Vector3(1, clampf(1. - k[1] / k[2], .5, 1.5), 1)
	# ses
	ses.motor.pitch_scale = clampf(devir / 1000., .7, 2.9); ses.motor.volume_db = lerpf(-14., -6., clampf(absf(gaz) * .6 + devir / 5000., 0., 1.)) - (6. if icerde else 0.); ses.yol.volume_db = lerpf(-50., -12., clampf(absf(hiz) / 70., 0., 1.)); ses.yol.pitch_scale = lerpf(.7, 1.3, clampf(absf(hiz) / 100., 0., 1.))
	_cal("korna", korna or korna_kisa > 0.); _cal("siren_wail", siren == 1); _cal("siren_yelp", siren == 2); _cal("geri", vites < 0)
	# kameralar
	for v in [lcd_vp] + yan_vp.values() + ayna_vp.values(): var k: Camera3D = v.get_node("k"); k.global_transform = global_transform * (k.get_meta("yer") as Transform3D)
	if icerde: 
		for q in yan_vp: yan_vp[q].render_target_update_mode = SubViewport.UPDATE_ALWAYS if lcd_360 or (q == "arka" and vites < 0) else SubViewport.UPDATE_DISABLED
		lcd_mat.set_shader_parameter("kip", lcd_kip); hud.queue_redraw()
const SIL_YON := 1.
# ------------------------------------------------ fare ile secim
func _dugme(u: float, v: float) -> Vector3: return Vector3(.16 + u, 1.47 + v * .9913, -(.5567 + v * .1318))
func dugmeler() -> Array:
	var l := []; var a := ["far", "uzun", "sis", "park", "sol", "sag", "dortlu", "silecek", "on_kapilar", "sol_kapilar", "sag_kapilar", "arka_kapilar", "kaput"]
	for i in a.size(): l.append([_dugme(-.0975 + (i % 8) * .045, -.0515 if i < 8 else -.110), .021, a[i]])
	var p := ["tepe", "siren", "yelp", "wail", "korna", "lcd", "projektor_on", "projektor_arka", "ic", "360", "on_kapilar", "orta_kapilar", "arka_kapilar", "kaput", "tum"]
	for i in 15: l.append([_dugme(-.105 + .33 * (432. + (i % 5) * 122.) / 1024., .252 - .107 * (116. + (i / 5) * 142.) / 512.), .018, p[i]])
	l.append([Vector3(-.48, 1.535, -.42), .07, "korna"]); l.append([Vector3(0, 1.96, -.68), .16, "lcd"]); return l
func isin(o: Vector3, y: Vector3) -> String:
	## dunya isinini kapi, kaput ve kabin dugmeleriyle kesistirir; komut adi dondurur
	var g := global_transform.affine_inverse(); var p := g * o; var r := (g.basis * y).normalized()
	if icerde:
		var en := .0; var ad := ""
		for q in dugmeler():
			var t: float = (q[0] - p).dot(r); if t <= 0.: continue
			var u: float = (p + r * t).distance_to(q[0]) / q[1]; if u < 1. and (ad == "" or u < en): en = u; ad = q[2]
		if ad != "": return ad
	var yakin := 99.; var sec := ""
	for a in KAPILAR:
		var n: MeshInstance3D = dugum[a]; var m := global_transform.affine_inverse() * n.global_transform; var mi := m.affine_inverse(); var c: AABB = n.mesh.get_aabb(); var s = c.grow(.01).intersects_ray(mi * p, mi.basis * r)
		if s != null: var t: float = (m * (s as Vector3)).distance_to(p); if t < yakin: yakin = t; sec = a
	return sec
