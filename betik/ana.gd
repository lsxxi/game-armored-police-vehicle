extends Node3D
## Oyun akisi: kamera, klavye ve fare kumandasi, ekran bilgisi. "-- test" ve "-- cek=" kipleri sinama.gd icinde.
const KAM := ["Takip", "Serbest dönüş", "Sürücü koltuğu", "Kabin (orta)", "Arka bölme", "Teker"]
var arac := Arac.new(); var dunya := Dunya.new(); var kam := Camera3D.new(); var arayuz := Arayuz.new()
var kip := 0; var yaw := .65; var pit := .24; var uzak := 8.6; var bak := Vector2.ZERO; var fov := 62.; var bosta := 0.
var basili := false; var suruklendi := 0.; var fare_surus := false; var fare_gaz := 0.; var otomatik := {}
func _ready() -> void:
	add_child(dunya); add_child(arac); arac.position = Vector3(0, .05, 12); add_child(kam); kam.current = true; kam.far = 900.; kam.near = .1; add_child(arayuz); arayuz.arac = arac; arayuz.ana = self
	arac.bildirim.connect(arayuz.bildir); arac.durum.park = true
	for s in OS.get_cmdline_user_args(): if s.begins_with("test") or s.begins_with("cek="): var t: Node = load("res://betik/sinama.gd").new(); t.ana = self; t.arg = s; add_child(t); break
func kamera_sec(k: int) -> void: kip = posmod(k, KAM.size()); bak = Vector2.ZERO; arac.icerde = kip in [2, 3, 4]; arayuz.bildir("Kamera: " + KAM[kip]); _kamera(0.)
func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventMouseButton:
		if e.button_index == MOUSE_BUTTON_WHEEL_UP: uzak = maxf(4.2, uzak * .92); fov = maxf(28., fov - 3.)
		elif e.button_index == MOUSE_BUTTON_WHEEL_DOWN: uzak = minf(22., uzak * 1.08); fov = minf(80., fov + 3.)
		elif e.button_index in [MOUSE_BUTTON_LEFT, MOUSE_BUTTON_RIGHT] and not fare_surus:
			if e.pressed: basili = true; suruklendi = 0.
			else:
				basili = false
				if suruklendi < 6. and e.button_index == MOUSE_BUTTON_LEFT: var s := sec(e.position); if s != "": arac.komut(s)
	elif e is InputEventMouseMotion:
		if basili:
			suruklendi += e.relative.length(); bosta = 2.5
			if kip in [2, 3, 4]: bak.x = clampf(bak.x - e.relative.x * .0032, -2.6, 2.6); bak.y = clampf(bak.y - e.relative.y * .0032, -1.1, .9)
			else: yaw -= e.relative.x * .006; pit = clampf(pit + e.relative.y * .005, -.05, 1.45)
		elif not fare_surus: arayuz.ipucu(sec(e.position), e.position)
	elif e is InputEventKey and e.pressed and not e.echo:
		match e.physical_keycode:
			KEY_C: kamera_sec(kip + 1)
			KEY_L: arac.komut("far")
			KEY_K: arac.komut("uzun")
			KEY_G: arac.komut("sis")
			KEY_Q: arac.komut("sol")
			KEY_E: arac.komut("sag")
			KEY_X: arac.komut("dortlu")
			KEY_V: arac.komut("silecek")
			KEY_B: arac.komut("tepe")
			KEY_N: arac.komut("siren")
			KEY_P: arac.komut("projektor_on")
			KEY_O: arac.komut("projektor_arka")
			KEY_I: arac.komut("ic")
			KEY_T: arac.komut("lcd")
			KEY_Y: arac.komut("360")
			KEY_1: arac.komut("on_sol")
			KEY_2: arac.komut("on_sag")
			KEY_3: arac.komut("orta_sol")
			KEY_4: arac.komut("orta_sag")
			KEY_5: arac.komut("arka_sol")
			KEY_6: arac.komut("arka_sag")
			KEY_7: arac.komut("kaput")
			KEY_0: arac.komut("tum")
			KEY_J: dunya.saat_ayarla(not dunya.gece); arayuz.bildir("Gece" if dunya.gece else "Gündüz")
			KEY_M: fare_surus = not fare_surus; basili = false; arayuz.bildir("Fare ile sürüş " + ("açık: sol tuş gaz, sağ tuş fren, sağa-sola direksiyon" if fare_surus else "kapalı"))
			KEY_R: duzelt()
			KEY_F1, KEY_H when e.physical_keycode == KEY_F1: arayuz.yardim_degistir()
			KEY_F11: get_window().mode = Window.MODE_WINDOWED if get_window().mode == Window.MODE_FULLSCREEN else Window.MODE_FULLSCREEN
			KEY_ESCAPE: get_tree().quit()
func sec(p: Vector2) -> String: return arac.isin(kam.project_ray_origin(p), kam.project_ray_normal(p))
func duzelt() -> void:
	var y := arac.global_rotation.y; arac.global_transform = Transform3D(Basis(Vector3.UP, y), arac.global_position + Vector3(0, .6, 0)); arac.linear_velocity = Vector3.ZERO; arac.angular_velocity = Vector3.ZERO; arayuz.bildir("Araç düzeltildi")
func tus(a: Key, b: Key) -> float: return 1. if Input.is_physical_key_pressed(a) or Input.is_physical_key_pressed(b) else 0.
func _process(d: float) -> void:
	if otomatik.is_empty():
		var g := tus(KEY_W, KEY_UP) - tus(KEY_S, KEY_DOWN); var y := tus(KEY_D, KEY_RIGHT) - tus(KEY_A, KEY_LEFT)
		if fare_surus:
			var x := (get_viewport().get_mouse_position().x / get_viewport().get_visible_rect().size.x - .5) * 2.6; if absf(x) > .06 and y == 0.: y = clampf(x, -1., 1.)
			g += (1. if Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT) else 0.) - (1. if Input.is_mouse_button_pressed(MOUSE_BUTTON_RIGHT) else 0.)
		arac.gaz = clampf(g, -1., 1.); arac.direksiyon = y; arac.el_freni = Input.is_physical_key_pressed(KEY_SPACE); arac.korna = Input.is_physical_key_pressed(KEY_H)
	else: arac.gaz = otomatik.get("gaz", 0.); arac.direksiyon = otomatik.get("dir", 0.); arac.el_freni = otomatik.get("el", false); arac.korna = false
	_kamera(d)
func _kamera(d: float) -> void:
	bosta -= d; var t := arac.global_transform; var hd := t.origin + Vector3(0, 1.35, 0)
	match kip:
		0, 1:
			if kip == 0 and not basili and bosta < 0. and absf(arac.hiz) > 4.: yaw = lerp_angle(yaw, 0. if arac.hiz > 0. else PI, 1. - exp(-d * 1.8)); pit = lerpf(pit, .24, 1. - exp(-d * 1.2))
			var y := yaw + (arac.global_rotation.y if kip == 0 else 0.); var p := hd + Vector3(sin(y) * cos(pit), sin(pit), cos(y) * cos(pit)) * uzak; p.y = maxf(p.y, .25); kam.fov = 50.; kam.near = .1; kam.look_at_from_position(p, hd)
		2, 3, 4:
			var yer: Vector3 = [Vector3(-.48, 2.03, .02), Vector3(.0, 2.02, .24), Vector3(0, 1.94, -.45)][kip - 2]; var don := (PI if kip == 4 else 0.) + bak.x; kam.fov = fov; kam.near = .02
			kam.global_transform = t * Transform3D(Basis.from_euler(Vector3((-.20 if kip == 2 else -.33 if kip == 3 else -.16) + bak.y, don, 0)), yer)
		5: kam.fov = 55.; kam.near = .05; kam.look_at_from_position(t * Vector3(-2.35, .85, .5), t * Vector3(-1.15, .6, -1.9))
