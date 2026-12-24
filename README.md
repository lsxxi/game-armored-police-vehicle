# Jandarma zırhlı aracı: sürülebilir 3B zırhlı araç (Godot 4.7)

> 🇬🇧 A short English summary is at the [end of this page](#english).

![Zırhlı aracın ön çapraz görünüşü](docs/img/kapak.jpg)

Türk jandarma renklerinde, 4x4 zırhlı bir araç modeli ve onu sürebileceğiniz küçük bir Godot dünyası. Kapılar ve kaput açılır, silecekler siler, farlar ve tepe lambaları yanar, siren çalar, kabindeki düğmeler tıklanır. Ön camdaki LCD ekran dışarıyı gündüz, gece ve termal kipte gösterir.

Model, dokular ve sesler `kaynak/` klasöründeki Python koduyla üretilir.

> **Ücretsizdir.** Bu proje, oyun yapmayı öğrenen genç yazılımcılara destek olmak için paylaşıldı. İndirebilir, inceleyebilir, değiştirebilir ve ticari olanlar dahil kendi oyununuzda kullanabilirsiniz. Ayrıntı: [Lisans](#kaynaklar-markalar-ve-lisans).

| | |
|---|---|
| **Üçgen sayısı** | 486.102 (dört tekerlek ve stepne dahil) |
| **Açılan parça** | 7 (dört yan kapı, iki arka kapı, kaput) |
| **Model dosyaları** | `model/` klasöründe GLB, toplam yaklaşık 14 MB |
| **Otomatik test** | 51 kontrol, hepsi geçiyor |

| Yandan | Kapılar açık |
|---|---|
| ![Yandan görünüş](docs/img/yan.jpg) | ![Kapılar açık](docs/img/kapilar.jpg) |
| **Sürücü kabini** | **Arka bölme** |
| ![Sürücü kabini](docs/img/kabin.jpg) | ![Arka bölme](docs/img/arka_bolme.jpg) |
| **Oyun içi** | **Gece** |
| ![Oyun içi](docs/img/oyun.jpg) | ![Gece](docs/img/gece.jpg) |

## Çalıştırma

Git bilmiyorsanız [projeyi ZIP olarak indirip](https://github.com/lsxxi/game-armored-police-vehicle/archive/refs/heads/main.zip) bir klasöre çıkarın. Git kullanıyorsanız:

```bash
git clone https://github.com/lsxxi/game-armored-police-vehicle.git
```

1. [Godot 4.7](https://godotengine.org/download) sürümünü indirin.
2. `project.godot` dosyasını Godot ile açıp <kbd>F5</kbd> tuşuna basın.

Windows'ta `godot.exe` PATH içindeyse veya `GODOT` ortam değişkeni Godot'nun yolunu gösteriyorsa, bir kez Godot ile açtıktan sonra `BASLAT.bat` dosyasına çift tıklamak yeter.

## Kontroller

| Tuş | İş |
|---|---|
| W A S D / oklar | Gaz, fren-geri, direksiyon |
| Boşluk / H | El freni / korna |
| M | Fare ile sürüş (sol tuş gaz, sağ tuş fren) |
| C | Kamera: takip, serbest, sürücü, kabin, arka bölme, teker |
| Fare | Sürükle: bak. Tekerlek: yaklaş. Tık: kapı, kaput, kabin düğmesi |
| 1 2 3 4 | Ön ve orta kapılar |
| 5 6 7 / 0 | Arka kapılar, kaput / hepsi |
| L K G | Park-kısa / uzun / sis farı |
| Q E X | Sol, sağ sinyal / dörtlü |
| V | Silecek (yavaş, hızlı, kapalı) |
| B N | Tepe lambası / siren |
| P O I | Ön, arka projektör / iç ışık |
| T Y | LCD gündüz-gece-termal / çevre kameraları |
| J R | Gece-gündüz / aracı düzelt |
| F1 F11 Esc | Tuş listesi / tam ekran / çıkış |

## Kendi oyununuzda kullanma

1. Godot 4.7'de Forward+ ile yeni bir proje açın.
2. Bu depodan `model`, `doku`, `efekt`, `ses` ve `betik` klasörlerini projenizin ana klasörüne kopyalayın. Klasör adlarını değiştirmeyin, çünkü kod dosyaları bu yollardan yükler.
3. Yeni bir 3B sahne oluşturun, kök düğüme (`Node3D`) şu betiği ekleyin ve <kbd>F6</kbd> ile çalıştırın:

```gdscript
extends Node3D

var arac := Arac.new()
var kamera := Camera3D.new()

func _ready() -> void:
	# Zemin
	var zemin := CSGBox3D.new()
	zemin.size = Vector3(200, 1, 200)
	zemin.position.y = -0.5
	zemin.use_collision = true
	add_child(zemin)

	# Güneş
	var gunes := DirectionalLight3D.new()
	gunes.rotation_degrees = Vector3(-50, -40, 0)
	add_child(gunes)

	# Araç
	arac.position.y = 0.1
	add_child(arac)
	arac.komut("tepe")    # tepe lambasını yakar
	arac.komut("on_sol")  # sol ön kapıyı açar

	add_child(kamera)

func _physics_process(_delta: float) -> void:
	arac.gaz = Input.get_axis("ui_down", "ui_up")  # eksi değer: fren, sonra geri
	arac.direksiyon = Input.get_axis("ui_left", "ui_right")

	kamera.position = arac.position + Vector3(-6, 4, -8)
	kamera.look_at(arac.position + Vector3.UP)
```

Ok tuşlarıyla sürebilirsiniz. `arac.komut(...)` ile kullanılabilecek bazı adlar:

| Ad | İş |
|---|---|
| `on_sol`, `on_sag`, `orta_sol`, `orta_sag`, `arka_sol`, `arka_sag`, `kaput` | Kapıyı veya kaputu açar, kapatır |
| `far`, `uzun`, `sis`, `projektor_on`, `projektor_arka`, `ic` | Işıklar |
| `sol`, `sag`, `dortlu` | Sinyaller |
| `tepe`, `siren`, `silecek` | Tepe lambası, siren, silecek |

**Nereden okumaya başlamalı?** `betik/ana.gd` tuşları ve kamerayı, `betik/arac.gd` aracın kendisini, `betik/dunya.gd` çevreyi kurar. Bir sayıyı değiştirip oyunu yeniden çalıştırmak öğrenmenin en kolay yoludur.

## Model dosyaları

GLB dosyaları Blender'da ve glTF destekleyen başka programlarda da açılır. Orada malzemeler düz görünür, çünkü boya, doku ve cam ayarları Godot tarafında `betik/malzeme.gd` ile verilir.

| Dosya | İçerik |
|---|---|
| `govde.glb` | Dış gövde, kapılar, kaput, silecekler |
| `alt.glb` | Şasi, dingiller, yaylar, motor |
| `ic.glb` | Kabin, koltuklar, direksiyon, göstergeler, LCD ekran |
| `teker.glb` | Tek tekerlek; dört köşede ve stepnede kullanılır |
| `agac.glb` | Çevredeki ağaçlar |

## Yeniden üretme ve test

Yalnızca sürmek için gerekmez. Blender 5.3, Git Bash ile Python (`numpy`, `Pillow`) ister; doku betikleri Windows yazı tiplerini kullanır.

```bash
export BLENDER="/yol/blender" GODOT="/yol/godot"
bash kaynak/derle.sh "govde alt ic teker doku"   # modeli ve dokuları üretir
bash kaynak/sina.sh                              # sürüş, kapı ve ışık testleri
```

## Kaynaklar, markalar ve lisans

- Model, dokular, sesler ve kod bu proje için üretildi; hazır 3B model, doku paketi veya ses kaydı kullanılmadı.
- Biçim, referans görsellerden okundu. Dağıtım hakları bilinmediği için bu görseller depoya eklenmedi.

> **Bağımsız proje.** Jandarma adı ve amblemi Jandarma Genel Komutanlığı'na, BMC adı ve logosu sahibine aittir. Bu proje bu kurumlarla bağlantılı değildir; onlar tarafından desteklenmez veya onaylanmaz.

### Lisans

| Ne | Lisans | Kısaca |
|---|---|---|
| Kod: `betik/`, `efekt/`, `kaynak/` ve öbür proje dosyaları | [MIT](LICENSE) | Serbestçe kullanın; kodu paylaşırken lisans metnini koruyun. |
| 3B model, doku, ses ve görseller: `model/`, `doku/`, `ses/`, `docs/img/` | [CC BY 4.0](LICENSE-ASSETS) | Serbestçe kullanın ve değiştirin; kaynağı ve değişiklik yaptıysanız bunu belirtin. |

Oyununuzun "Emeği geçenler" bölümüne şunu yazmanız yeterlidir:

> Jandarma zırhlı aracı: lsxxi, https://github.com/lsxxi/game-armored-police-vehicle, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)

Bu lisanslar Jandarma ve BMC adlarını, amblemlerini ve logolarını kapsamaz; o haklar sahiplerinindir. Oyununuzu yayımlayacaksanız bunları kendi tasarımınızla değiştirmeniz önerilir. Amblem ve şeritler `doku/boya_*.png` ile `doku/arma.png` dosyalarındadır; BMC logosu ise modelin parçasıdır.

---

## English

**Free to use.** Shared to support young developers who are learning to make games. Code is [MIT](LICENSE); the model, textures, sounds and pictures are [CC BY 4.0](LICENSE-ASSETS), so credit "lsxxi" with a link to this repository. Commercial use is allowed.

**A drivable 3D armoured 4x4 in Turkish Gendarmerie livery for Godot 4.7.** The model, textures and sounds are generated by the Python scripts in `kaynak/`.

- 486,102 triangles, with a full cab, rear compartment, engine bay and underbody
- Six doors and a bonnet that open, working wipers, lights, beacons and siren
- Clickable cab buttons and a windscreen LCD with day, night and thermal modes
- 51 automated checks, all passing

**Run it:** open `project.godot` in [Godot 4.7](https://godotengine.org/download) and press <kbd>F5</kbd>. Drive with <kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd>, change camera with <kbd>C</kbd>, and press <kbd>F1</kbd> for all keys. To use the vehicle in your own project, copy `model`, `doku`, `efekt`, `ses` and `betik`, then add `Arac.new()` to a scene. The GLB files in `model/` also open in Blender, without the Godot materials.

**Notice:** independent project, not affiliated with or endorsed by the Turkish Gendarmerie or BMC; names, emblems and logos belong to their owners and are not covered by the licences above.
