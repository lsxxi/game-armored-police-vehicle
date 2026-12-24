extends Node
## Otomatik denetim. test=<grup> (surus | kapi | isik | hepsi) veya cek=ad,ad klasor=...
var ana; var arg := ""; var hata := 0; var say := 0
func _ready() -> void: _kos.call_deferred()
func b(sn: float) -> void: await get_tree().create_timer(sn, true, false, false).timeout
func kont(ad: String, d: bool, ek := "") -> void: say += 1; hata += 0 if d else 1; print("  [%s] %s %s" % ["TAMAM" if d else "HATA ", ad, ek])
func _tus(k: Key) -> void:
	for p in [true, false]: var e := InputEventKey.new(); e.physical_keycode = k; e.keycode = k; e.pressed = p; Input.parse_input_event(e); await get_tree().process_frame
func _tikla(p: Vector2) -> void:
	for q in [true, false]: var e := InputEventMouseButton.new(); e.button_index = MOUSE_BUTTON_LEFT; e.pressed = q; e.position = p; e.global_position = p; ana._unhandled_input(e); await get_tree().process_frame
func _kos() -> void:
	var a: Arac = ana.arac; await b(1.2)
	if arg.begins_with("cek="): await _cek(); get_tree().quit(); return
	Engine.time_scale = 2.; Engine.max_physics_steps_per_frame = 16; var g := arg.get_slice("=", 1) if "=" in arg else "hepsi"
	if g in ["surus", "hepsi"]: await _surus(a)
	if g in ["kapi", "hepsi"]: await _kapi(a)
	if g in ["isik", "hepsi"]: await _isik(a)
	print("SONUC %s: %d kontrol, %d hata" % [g, say, hata]); get_tree().quit(1 if hata else 0)
func _surus(a: Arac) -> void:
	kont("araç yerde dengede", absf(a.global_position.y) < .06 and a.global_basis.y.dot(Vector3.UP) > .999, "y=%.3f" % a.global_position.y)
	var tm := true; for w in a.tekerler: tm = tm and w.is_in_contact()
	kont("dört teker yere basıyor", tm); var z0 := a.global_position; var tr0: Basis = a.tekerler[0].basis
	var e := InputEventKey.new(); e.physical_keycode = KEY_W; e.pressed = true; Input.parse_input_event(e); await b(3.5)
	kont("W ile ileri gidiyor", a.hiz > 15. and a.global_position.z < z0.z - 5., "hız=%.0f km/sa" % a.hiz); kont("tekerlekler dönüyor", not a.tekerler[0].basis.is_equal_approx(tr0)); kont("vites büyüyor", a.vites > 1, "vites=%d" % a.vites)
	e = e.duplicate(); e.pressed = false; Input.parse_input_event(e); ana.otomatik = {"el": false, "gaz": -1.}; var h0 := a.hiz; var fr := false
	for i in 40: await b(.05); fr = fr or Malzeme.al("isik_fren").emission_energy_multiplier > 5.; if a.hiz < 1.: break
	kont("S ile fren yapıyor", a.hiz < h0 * .4, "%.0f -> %.0f" % [h0, a.hiz]); kont("fren lambası yandı", fr); await b(2.5); kont("geri gidiyor", a.hiz < -3., "%.0f" % a.hiz); kont("geri lambası yandı", Malzeme.al("isik_geri").emission_energy_multiplier > 1.)
	ana.otomatik = {"el": true}; await b(2.); kont("el freni durduruyor", absf(a.hiz) < 1.); a.global_transform = Transform3D(Basis(), Vector3(0, .05, 30)); a.linear_velocity = Vector3.ZERO; await b(.4)
	for s in [["D", 1.], ["A", -1.]]:
		a.global_transform = Transform3D(Basis(), Vector3(0, .05, 30)); a.linear_velocity = Vector3.ZERO; a.angular_velocity = Vector3.ZERO; await b(.3); ana.otomatik = {"gaz": .7, "dir": s[1]}; await b(2.4); var yn: float = -a.global_basis.z.x * s[1]
		kont("%s ile dönüyor" % s[0], yn > .15, "%.2f" % yn); kont("direksiyon simidi dönüyor (%s)" % s[0], absf(a.dugum.direksiyon.rotation.z) > .3); kont("ön tekerlek kırılıyor (%s)" % s[0], a.steering * s[1] < -.1)
	ana.otomatik = {"el": true}; a.global_transform = Transform3D(Basis(), Vector3(-22, .1, 24)); a.linear_velocity = Vector3.ZERO; a.angular_velocity = Vector3.ZERO; await b(.4); ana.otomatik = {"gaz": .55}; var my := 0.; var dik := 1.
	for i in 90: await b(.05); my = maxf(my, a.global_position.y); dik = minf(dik, a.global_basis.y.y)
	kont("rampaya tırmanıyor", my > .9, "en yüksek=%.2f m" % my); kont("rampada devrilmiyor", dik > .8, "%.2f" % dik)
	ana.otomatik = {"el": true}; a.global_transform = Transform3D(Basis(Vector3.UP, 0), Vector3(-100, .1, 95)); a.linear_velocity = Vector3.ZERO; a.angular_velocity = Vector3.ZERO; await b(.4); ana.otomatik = {"gaz": 1.}; await b(9.5); kont("yolda 60 km/sa üstüne çıkıyor", a.hiz > 60., "%.0f km/sa" % a.hiz); kont("düz gidiyor", absf(a.global_position.x + 100.) < 1.5, "%.2f m" % (a.global_position.x + 100.)); ana.otomatik = {"el": true}; await b(1.)
func _kapi(a: Arac) -> void:
	ana.otomatik = {"el": true}; var t := {"on_sol": KEY_1, "on_sag": KEY_2, "orta_sol": KEY_3, "orta_sag": KEY_4, "arka_sol": KEY_5, "arka_sag": KEY_6, "kaput": KEY_7}; var once := {}
	for k in t: var m: MeshInstance3D = a.dugum[k]; once[k] = m.transform * m.mesh.get_aabb().get_center(); await _tus(t[k])
	await b(2.2)
	for k in t:
		var m: MeshInstance3D = a.dugum[k]; var c := m.transform * m.mesh.get_aabb().get_center(); var d: Vector3 = c - once[k]; var dis: bool = {"on": d.x * signf(once[k].x) > .3, "or": d.x * signf(once[k].x) > .3, "ar": d.z > .25, "ka": d.y > .3}[k.left(2)]
		kont("%s dışa açılıyor" % Arac.KAPI_ADI[k], dis and a.oran[k] == 1., "kayma=%.2v" % d)
	await _tus(KEY_0); await b(2.2); var kp := true; for k in t: kp = kp and a.oran[k] == 0. and (a.dugum[k] as Node3D).transform.is_equal_approx(a.dugum[k].get_meta("ilk"))
	kont("0 hepsini kapatıyor", kp)
	# fare ile kapi
	ana.kamera_sec(1); ana.yaw = -PI / 2.; ana.pit = .05; ana.uzak = 7.; await b(.2); var p: Vector2 = ana.kam.unproject_position(a.global_transform * Vector3(-1.23, 1.35, .7)); kont("fare orta kapıyı buluyor", ana.sec(p) == "orta_sol", ana.sec(p)); await _tikla(p); await b(1.8); kont("tıklama kapıyı açtı", a.oran.orta_sol == 1.); a.kapi("orta_sol", false); await b(1.8)
	# kabin dugmeleri
	ana.kamera_sec(3); await b(.2); var iyi := 0; var l := a.dugmeler()
	for q in l: var s: String = a.isin(ana.kam.global_position, (a.global_transform * (q[0] as Vector3) - ana.kam.global_position)); iyi += 1 if s == q[2] else 0
	kont("kabin düğmeleri tıklanabiliyor", iyi == l.size(), "%d/%d" % [iyi, l.size()])
	for i in 4: await _tus(KEY_V) if i == 0 else null; if i > 0: await b(.35)
	var n0: Basis = a.dugum.silecek_1.basis; await b(.3); kont("silecekler çalışıyor", a.silecek == 1 and not a.dugum.silecek_1.basis.is_equal_approx(n0)); var enc := 0.; for i in 40: await b(.05); enc = maxf(enc, a.dugum.silecek_1.basis.get_rotation_quaternion().get_angle())
	kont("silecek tam süpürüyor", enc > 1.3, "%.0f derece" % rad_to_deg(enc)); await _tus(KEY_V); await _tus(KEY_V); await b(2.2); kont("silecek yerine dönüyor", a.dugum.silecek_1.transform.is_equal_approx(a.dugum.silecek_1.get_meta("ilk")))
func _isik(a: Arac) -> void:
	ana.otomatik = {"el": true}; a.durum.park = false
	for q in [[KEY_K, "uzun", "isik_uzun"], [KEY_G, "sis", "isik_sis"], [KEY_P, "projektor_on", "isik_projektor_on"], [KEY_O, "projektor_arka", "isik_projektor_arka"], [KEY_I, "ic", "isik_ic"]]:
		await _tus(q[0]); await b(.1); var y: bool = a.isik[q[2]][0].visible and Malzeme.al(q[2]).emission_energy_multiplier > 1.; await _tus(q[0]); await b(.1); kont("%s yanıp sönüyor" % Arac.DURUM_ADI[q[1]], y and not a.isik[q[2]][0].visible)
	await _tus(KEY_L); await _tus(KEY_L); await b(.1); kont("kısa far açılıyor", a.durum.kisa and a.isik.isik_kisa[0].visible); await _tus(KEY_L); await b(.1); kont("farlar kapanıyor", not a.isik.isik_kisa[0].visible)
	for q in [[KEY_Q, true, false, "sol sinyal"], [KEY_E, false, true, "sağ sinyal"], [KEY_X, true, true, "dörtlü flaşör"]]:
		a.sinyal = 0; await _tus(q[0]); var s := [0, 0]; var o := [false, false]
		for i in 100: await b(.03); for j in 2: var y: bool = a.isik["sinyal_on_" + ["sol", "sag"][j]][0].visible; if y != o[j]: s[j] += 1; o[j] = y
		kont("%s yanıp sönüyor" % q[3], (s[0] > 4) == q[1] and (s[1] > 4) == q[2], str(s)); await _tus(q[0])
	await _tus(KEY_B); var kr := 0; var mv := 0; for i in 60: await b(.02); kr += int(a.isik.tepe_k[0].visible); mv += int(a.isik.tepe_m[0].visible)
	kont("tepe lambası kırmızı-mavi çakıyor", kr > 4 and mv > 4, "%d/%d" % [kr, mv]); await _tus(KEY_B); await _tus(KEY_N); await b(.1); kont("siren çalıyor", a.ses.siren_wail.playing); await _tus(KEY_N); await _tus(KEY_N); await b(.1); kont("siren susuyor", not a.ses.siren_wail.playing and not a.ses.siren_yelp.playing)
	ana.kamera_sec(3); await b(.4); var im: Image = a.lcd_vp.get_texture().get_image(); var h := {}; for x in range(0, im.get_width(), 48): for y in range(0, im.get_height(), 32): h[im.get_pixel(x, y).to_rgba32() >> 12] = 1
	kont("LCD ön kamerayı gösteriyor", h.size() > 60, "%d renk" % h.size()); var o1 := im.get_data(); a.global_rotate(Vector3.UP, .4); await b(.3); kont("LCD görüntüsü canlı", a.lcd_vp.get_texture().get_image().get_data() != o1)
	for i in 2: await _tus(KEY_T); 
	kont("LCD gece/termal kipi", a.lcd_kip == 2); await _tus(KEY_T); await _tus(KEY_Y); await b(.3); kont("çevre kameraları açılıyor", a.yan_vp.sol.render_target_update_mode == SubViewport.UPDATE_ALWAYS); await _tus(KEY_Y)
	var f0 := Engine.get_frames_drawn(); var t0 := Time.get_ticks_msec(); while Time.get_ticks_msec() - t0 < 3000: await get_tree().process_frame
	print("  kare hızı (kabin, LCD ve aynalar açık): %.0f" % ((Engine.get_frames_drawn() - f0) / 3.))
	ana.kamera_sec(0); await b(.6); f0 = Engine.get_frames_drawn(); t0 = Time.get_ticks_msec(); while Time.get_ticks_msec() - t0 < 3000: await get_tree().process_frame
	print("  kare hızı (dış görünüş): %.0f" % ((Engine.get_frames_drawn() - f0) / 3.))
func _cek() -> void:
	var kl := "."; for s in OS.get_cmdline_user_args(): if s.begins_with("klasor="): kl = s.trim_prefix("klasor=")
	var a: Arac = ana.arac; ana.arayuz.yardim.visible = "yardim" in arg; ana.otomatik = {"el": true}
	for ad in arg.trim_prefix("cek=").split(","):
		var gc := ad.contains("gece"); ana.dunya.saat_ayarla(gc); a.global_transform = Transform3D(Basis(), Vector3(0, .02, 12)); a.linear_velocity = Vector3.ZERO; a.angular_velocity = Vector3.ZERO; a.lcd_kip = 0; a.lcd_360 = false; a.durum.ic = false; a.silecek = 0
		for k in a.hedef: a.hedef[k] = 1. if ad.contains("acik") else 0.; a.oran[k] = a.hedef[k]
		for k in ["kisa", "uzun", "sis", "tepe", "projektor_on"]: a.durum[k] = gc
		a.durum.tepe = true; ana.kamera_sec(0); ana.yaw = PI + .62; ana.pit = .16; ana.uzak = 9.5; ana.fov = 66.; ana.bosta = 99.
		if ad.contains("arka"): ana.yaw = -.6
		if ad.contains("yan"): ana.yaw = -PI / 2.; ana.pit = .04; ana.uzak = 10.
		if ad.contains("on"): ana.yaw = PI
		if ad.contains("kabin"): ana.kamera_sec(3)
		if ad.contains("surucu"): ana.kamera_sec(2)
		if ad.contains("bolme"): ana.kamera_sec(4); a.durum.ic = true
		if ad.contains("360"): a.lcd_360 = true
		if ad.contains("termal"): a.lcd_kip = 2
		if ad.contains("teker"): ana.kamera_sec(5)
		if ad.contains("silecek"): a.sil_faz = .4; a.silecek = 1; ana.yaw = PI + .2; ana.pit = .35; ana.uzak = 5.5
		await b(.5)
		if ad.contains("silecek"): while absf(fmod(a.sil_faz, 1.) - .4) > .05: await get_tree().process_frame
		while not (fmod(a.saat, .9) < .06 or fmod(a.saat, .9) > .46 and fmod(a.saat, .9) < .52): await get_tree().process_frame
		await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("%s/%s.png" % [kl, ad])
