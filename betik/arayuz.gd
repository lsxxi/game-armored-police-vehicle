class_name Arayuz
extends CanvasLayer
var arac: Arac; var ana; var yardim: PanelContainer; var bil := Label.new(); var bil_t := 0.; var ip := Label.new(); var gos := Control.new(); var F := SystemFont.new()
const TUS := [["W A S D / oklar", "sürüş, fren, geri"], ["Boşluk / H", "el freni / korna"], ["M", "fare ile sürüş"], ["C", "kamera değiştir (kabin dahil)"], ["Fare sürükle / tekerlek", "etrafına bak / yaklaş"], ["Fare tık", "kapı, kaput ve kabin düğmeleri"], ["1 2 3 4", "ön ve orta kapılar"], ["5 6 7 / 0", "arka kapılar, kaput / hepsi"], ["L K G", "park-kısa / uzun / sis farı"], ["Q E X", "sol, sağ sinyal / dörtlü"], ["V", "silecek (yavaş, hızlı)"], ["B N", "tepe lambası / siren"], ["P O I", "ön, arka projektör / iç ışık"], ["T Y", "LCD: gece, termal / çevre kameraları"], ["J R", "gece-gündüz / aracı düzelt"], ["F1 F11 Esc", "bu liste / tam ekran / çıkış"]]
func _ready() -> void:
	F.font_names = ["Bahnschrift", "Segoe UI", "Arial"]; add_child(gos); gos.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT); gos.mouse_filter = Control.MOUSE_FILTER_IGNORE; gos.draw.connect(_ciz)
	for l in [bil, ip]: add_child(l); l.add_theme_font_override("font", F); l.mouse_filter = Control.MOUSE_FILTER_IGNORE; l.add_theme_color_override("font_outline_color", Color(0, 0, 0, .8)); l.add_theme_constant_override("outline_size", 6)
	bil.set_anchors_and_offsets_preset(Control.PRESET_TOP_WIDE); bil.offset_top = 26.; bil.offset_bottom = 66.; bil.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; bil.add_theme_font_size_override("font_size", 24); ip.add_theme_font_size_override("font_size", 17); ip.add_theme_color_override("font_color", Color(1, .86, .5))
	yardim = PanelContainer.new(); var sb := StyleBoxFlat.new(); sb.bg_color = Color(.03, .06, .10, .82); sb.set_corner_radius_all(6); sb.set_content_margin_all(16); sb.border_width_left = 4; sb.border_color = Color("1d63a6"); yardim.add_theme_stylebox_override("panel", sb); add_child(yardim); yardim.position = Vector2(20, 20); yardim.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var g := GridContainer.new(); g.columns = 2; g.add_theme_constant_override("h_separation", 22); g.add_theme_constant_override("v_separation", 3); yardim.add_child(g)
	for t in TUS: for i in 2: var l := Label.new(); l.text = t[i]; l.add_theme_font_override("font", F); l.add_theme_font_size_override("font_size", 16); l.add_theme_color_override("font_color", Color("ffd27a") if i == 0 else Color("e6edf4")); g.add_child(l)
func yardim_degistir() -> void: yardim.visible = not yardim.visible
func bildir(t: String) -> void: bil.text = t; bil_t = 2.4
func ipucu(k: String, p: Vector2) -> void:
	ip.text = "" if k == "" else str(Arac.KAPI_ADI.get(k, Arac.DURUM_ADI.get(k, {"far": "Farlar", "sol": "Sol sinyal", "sag": "Sağ sinyal", "silecek": "Silecek", "siren": "Siren", "wail": "Siren: wail", "yelp": "Siren: yelp", "korna": "Korna", "lcd": "LCD görüş kipi", "360": "Çevre kameraları", "on_kapilar": "Ön kapılar", "orta_kapilar": "Orta kapılar", "arka_kapilar": "Arka kapılar", "sol_kapilar": "Sol kapılar", "sag_kapilar": "Sağ kapılar", "tum": "Bütün kapılar ve kaput"}.get(k, k)))); ip.position = p + Vector2(18, 8)
func _process(d: float) -> void: bil_t -= d; bil.modulate.a = clampf(bil_t * 2., 0., 1.); gos.queue_redraw()
func _ciz() -> void:
	if arac.icerde: return
	var s := gos.size; var o := Vector2(s.x - 40, s.y - 40); var w := Color(1, 1, 1, .95); var g := Color(1, 1, 1, .55)
	gos.draw_string_outline(F, o + Vector2(-260, -8), "%d" % absi(roundi(arac.hiz)), HORIZONTAL_ALIGNMENT_RIGHT, 170, 74, 8, Color(0, 0, 0, .45)); gos.draw_string(F, o + Vector2(-260, -8), "%d" % absi(roundi(arac.hiz)), HORIZONTAL_ALIGNMENT_RIGHT, 170, 74, w)
	gos.draw_string_outline(F, o + Vector2(-78, -8), "km/sa", HORIZONTAL_ALIGNMENT_LEFT, -1, 20, 5, Color(0, 0, 0, .45)); gos.draw_string(F, o + Vector2(-78, -8), "km/sa", HORIZONTAL_ALIGNMENT_LEFT, -1, 20, g); gos.draw_string_outline(F, o + Vector2(-78, -36), "R" if arac.vites < 0 else "D%d" % arac.vites, HORIZONTAL_ALIGNMENT_LEFT, -1, 28, 5, Color(0, 0, 0, .45)); gos.draw_string(F, o + Vector2(-78, -36), "R" if arac.vites < 0 else "D%d" % arac.vites, HORIZONTAL_ALIGNMENT_LEFT, -1, 28, Color("ffd27a"))
	gos.draw_rect(Rect2(o + Vector2(-250, 4), Vector2(250, 5)), Color(0, 0, 0, .45)); gos.draw_rect(Rect2(o + Vector2(-250, 4), Vector2(250. * clampf(arac.devir / 2700., 0., 1.), 5)), Color("3f9be8") if arac.devir < 2300. else Color("e8503f"))
	var f: bool = arac.get_meta("fl", false)
	for k in [-1, 1]: if f and (arac.durum.dortlu or arac.sinyal == k): var c := o + Vector2(-125 + k * 120, -98); gos.draw_colored_polygon([c + Vector2(k * 16, 0), c + Vector2(-k * 6, -13), c + Vector2(-k * 6, 13)], Color(.3, 1, .4))
