# Malee Coco — Product Showcase (concept mock)

Concept mock of a Fruup-inspired, interactive product showcase for **Malee Coco** (Thailand).

Live demo: https://piyaster11.github.io/malee-coco-showcase/

- **3D layers:** The young coconut halves, coconut-water splashes and droplets, coconut-meat chunks, ice cubes, palm leaves and drop shadows were rendered in C++ by a multi-threaded SDF raymarcher (renderer/renderer.cpp; build with: g++ -O3 -march=native -std=c++17 -pthread renderer.cpp -o renderer). Each SKU has three transparent 1200×1200 layers (back, front, shadow). renderer/build_layers.py regenerates them and composites previews.
- **Packs:** The official Malee Coco Thailand pack shots (5 SKUs: 100% PET, Namhom PET, 100% 330 ml carton, 100% 1 L carton, Namhom 1 L carton) are trimmed of empty edges and resized only, never redrawn, recolored or distorted.
- **Interactions:** switch between SKUs with the arrows, thumbnails or the left/right arrow keys; mouse parallax; a 6-pack tasting box ("My box") drawer; a 3D gift-note card that shows your typed message; a Pack details pop-up.
- Concept demo only: no prices, no checkout, no orders. It is not an official Malee publication.
