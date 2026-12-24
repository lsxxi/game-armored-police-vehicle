class_name LcdArayuz
extends Control
## LCD on ekranin ustune cizilen savas gorusu cizgileri (10.webp)
var arac: Arac
var F := SystemFont.new()
func _init() -> void: F.font_names = ["Bahnschrift", "Consolas", "Arial"]
func y(p: Vector2, t: String, b := 14, c := Color(.62, .95, .97, .95), h := HORIZONTAL_ALIGNMENT_LEFT, w := -1.) -> void: draw_string_outline(F, p, t, h, w, b, 5, Color(0, .05, .07, .6)); draw_string(F, p, t, h, w, b, c)
func _draw() -> void:
	var c := Color(.55, .95, .97, .85); var c2 := Color(.55, .95, .97, .35); var tu := Color(1, .72, .22, .95); var W := size.x; var H := size.y; var a := arac
	for k in [[Vector2(16, 14), Vector2(1, 1)], [Vector2(W - 16, 14), Vector2(-1, 1)], [Vector2(16, H - 14), Vector2(1, -1)], [Vector2(W - 16, H - 14), Vector2(-1, -1)]]: draw_polyline([k[0] + Vector2(0, 34) * k[1], k[0], k[0] + Vector2(70, 0) * k[1]], c, 2.)
	draw_rect(Rect2(0, 0, W, 70), Color(0, .07, .09, .32)); draw_rect(Rect2(0, H - 64, W, 64), Color(0, .07, .09, .32))
	# pusula seridi
	var yon := fposmod(rad_to_deg(-a.global_rotation.y), 360.); var mx := W * .5
	for i in range(-12, 13):
		var dg := snappedf(yon, 5.) + i * 5.; var x := mx + (dg - yon) * 5.; var b := int(roundf(dg)) % 15 == 0; draw_line(Vector2(x, 14), Vector2(x, 26 if b else 20), c, 1.5)
		if int(roundf(dg)) % 45 == 0: y(Vector2(x - 20, 44), ["K", "KD", "D", "GD", "G", "GB", "B", "KB"][int(fposmod(roundf(dg / 45.), 8.))], 16, c, HORIZONTAL_ALIGNMENT_CENTER, 40)
	draw_colored_polygon([Vector2(mx, 28), Vector2(mx - 6, 37), Vector2(mx + 6, 37)], tu); y(Vector2(mx - 30, 62), "%03d°" % int(yon), 17, Color.WHITE, HORIZONTAL_ALIGNMENT_CENTER, 60)
	# nisangah ve ufuk
	var o := Vector2(W * .505, H * .52); draw_arc(o, 34, 0, TAU, 40, c, 1.8, true); draw_arc(o, 24, .3, 1.2, 10, tu, 2.5, true); draw_arc(o, 24, 3.44, 4.34, 10, tu, 2.5, true)
	for v in [Vector2.UP, Vector2.DOWN, Vector2.LEFT, Vector2.RIGHT]: draw_line(o + v * 12, o + v * 44, c, 1.6)
	draw_line(Vector2(W * .52, 6), Vector2(W * .52, H - 6), c2, 1.5); draw_line(Vector2(W * .715, 6), Vector2(W * .715, H - 6), c2, 1.5)
	# serit kilavuzu: direksiyona gore kivrilir
	for s in [-1., 1.]:
		var p := PackedVector2Array()
		for i in 14: var z := 3.5 + i * 1.6; var yan: float = s * 1.35 - tan(a.steering) / 3.57 * z * z * .5; p.append(Vector2(W * .5 + yan / z * 640., H * .52 - 55. + 1.98 / z * 640.) + Vector2(0, 8))
		draw_polyline(p, Color(tu, .55), 2.5, true)
	# sol alt: hiz ve durum
	draw_string(F, Vector2(34, H - 26), "%d" % absi(roundi(a.hiz)), HORIZONTAL_ALIGNMENT_LEFT, -1, 46, Color.WHITE); y(Vector2(112, H - 28), "km/sa", 16); y(Vector2(180, H - 28), "VİTES " + ("R" if a.vites < 0 else str(a.vites)), 18, tu); y(Vector2(290, H - 28), "%d dev/dk" % int(a.devir), 16)
	draw_rect(Rect2(34, H - 20, 220, 5), c2, false, 1.); draw_rect(Rect2(35, H - 19, 218. * clampf(a.devir / 2700., 0., 1.), 3), tu)
	y(Vector2(34, 40), "ÖN KAMERA", 18); y(Vector2(34, 60), ["GÜNDÜZ", "GECE GÖRÜŞÜ", "TERMAL"][a.lcd_kip] + "  1536x320", 14); draw_circle(Vector2(168, 34), 5, Color(1, .15, .1, 1. if fmod(a.saat, 1.) < .6 else .2)); y(Vector2(180, 40), "KAYIT", 14, Color(1, .5, .45))
	var g := a.global_position; y(Vector2(W * .53, H - 28), "X %+07.1f  Y %+07.1f" % [g.x, -g.z], 15); y(Vector2(W * .53, H - 12), "EĞİM %+.1f°  YATIŞ %+.1f°" % [rad_to_deg(a.global_rotation.x), rad_to_deg(a.global_rotation.z)], 13)
	var uy := PackedStringArray()
	for k in a.hedef: if a.oran[k] > 0.: uy.append(Arac.KAPI_ADI[k])
	if a.el_freni: uy.append("El freni")
	if uy.size(): y(Vector2(W * .53, 52), "UYARI: " + ", ".join(uy.slice(0, 2)) + (" +%d" % (uy.size() - 2) if uy.size() > 2 else ""), 15, tu)
	if a.sinyal != 0 or a.durum.dortlu:
		if a.get_meta("fl", false): for s in [-1, 1]: if a.durum.dortlu or a.sinyal == s: draw_colored_polygon([Vector2(mx + s * 128, 40), Vector2(mx + s * 104, 26), Vector2(mx + s * 104, 54)], Color(.3, 1, .4))
	# nesne algilama
	var k: Camera3D = a.lcd_vp.get_node("k"); var n := 0
	for h in get_tree().get_nodes_in_group("algi"):
		var q: Vector3 = h.global_position + Vector3(0, .4, 0); var m := q.distance_to(k.global_position)
		if m > 60. or k.is_position_behind(q) or n > 7: continue
		var e := k.unproject_position(q); if e.x < 20 or e.x > W - 20 or e.y < 20 or e.y > H: continue
		n += 1; var r := clampf(430. / m, 9., 70.); for z in [Vector2(-1, -1), Vector2(1, -1), Vector2(1, 1), Vector2(-1, 1)]: draw_polyline([e + z * r - Vector2(z.x * r * .5, 0), e + z * r, e + z * r - Vector2(0, z.y * r * .5)], tu, 1.8)
		if m < 32.: y(e + Vector2(r + 5, -r + 12), "%s %.0f m" % [h.get_meta("ad", "CİSİM"), m], 14, tu)
	# radar
	var rc := Vector2(W - 92, 92); draw_circle(rc, 68, Color(0, .08, .10, .68)); for r in [22, 45, 68]: draw_arc(rc, r, 0, TAU, 48, c2, 1.4, true)
	draw_line(rc - Vector2(68, 0), rc + Vector2(68, 0), c2, 1.); draw_line(rc - Vector2(0, 68), rc + Vector2(0, 68), c2, 1.); var t := a.saat * 2.2
	for i in 10: draw_line(rc, rc + Vector2.from_angle(t - i * .05) * 68, Color(.4, 1, .9, .55 - i * .05), 2.)
	for h in get_tree().get_nodes_in_group("algi"): var l: Vector3 = a.global_transform.affine_inverse() * h.global_position; var v := Vector2(l.x, l.z) / 50. * 68.; if v.length() < 66.: draw_circle(rc + v, 3., tu)
	draw_colored_polygon([rc + Vector2(0, -7), rc + Vector2(-5, 6), rc + Vector2(5, 6)], Color.WHITE)
	# cevre kameralari
	var gs := []; if a.lcd_360: gs = [["sol", 24.], ["arka", W * .5 - 164.], ["sag", W - 352.]]
	elif a.vites < 0: gs = [["arka", W * .5 - 164.]]
	for q in gs:
		var rr := Rect2(q[1], 76, 328, 211); draw_texture_rect(a.yan_vp[q[0]].get_texture(), rr if q[0] != "arka" else Rect2(rr.position + Vector2(328, 0), Vector2(-328, 211)), false); draw_rect(rr, c, false, 2.); draw_rect(Rect2(rr.position, Vector2(150, 24)), Color(0, .1, .12, .75)); y(rr.position + Vector2(8, 18), {"sol": "SOL KAMERA", "sag": "SAĞ KAMERA", "arka": "ARKA KAMERA"}[q[0]], 15)
