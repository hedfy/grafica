# Mini-Scenă 3D: Sistem Solar Extins (Simulare Interactivă)

Acest proiect reprezintă o simulare 3D interactivă a unui mini-sistem solar, realizată în limbajul Python. Scena cuprinde Soarele (ca punct central de rotație și emisie de lumină), patru planete (Mercur, Venus, Pământ, Marte) și un satelit natural (Luna) care orbitează dinamic în jurul Pământului.

## 1. Tehnologii Utilizate
* **Python 3:** Limbajul de programare principal utilizat pentru scrierea logicii de simulare și calcul matematic.
* **VPython (Visual Python):** O bibliotecă grafică 3D puternică, bazată pe **WebGL**. A fost aleasă deoarece abstractizează gestionarea complexă a shaderelor și a matricilor, oferind o randare în timp real direct într-o fereastră interactivă de browser.
* **Math (Modul nativ Python):** Utilizat pentru implementarea funcțiilor trigonometrice necesare calculării orbitelor eliptice/circulare.

## 2. Structura și Logica Codului
Aplicația se bazează pe programarea procedurală îmbinată cu structuri de date (dicționare) pentru gestionarea eficientă a corpurilor cerești:
* **Sistemul de coordonate:** Spațiul virtual este tridimensional, definit prin `vector(x, y, z)`. Soarele este poziționat în originea axelor `(0, 0, 0)`.
* **Mecanica Orbitală Complexă:** * Planetele folosesc funcțiile matematice $\cos(\theta)$ și $\sin(\theta)$ pentru a calcula pozițiile pe planul orizontal (XZ) la fiecare cadru, înmulțite cu raza specifică a fiecărei orbite.
  * **Sistemul Pământ-Lună:** Luna folosește o mișcare relativă (offset matematic). Poziția ei se calculează dinamic adunând coordonatele curente ale Pământului cu o orbită secundară, mult mai rapidă: `poziție_Lună = poziție_Pământ + offset_trigonometric`.
* **Efecte Vizuale:** S-au integrat urme grafice (`make_trail=True`) pentru a permite utilizatorului vizualizarea clară a planelor orbitale și a diferențelor de viteză dintre corpuri.

## 3. Previzualizare Scenă
![Preview Scenă Sistem Solar](scene-preview.png)

## 4. Ghid de Rulare și Utilizare
1. Clonați acest repository local.
2. Instalați biblioteca grafică rulând în terminal comanda:
   ```bash
   pip install vpython