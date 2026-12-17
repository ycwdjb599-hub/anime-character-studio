# 斜脸和神态 / Head troubleshooting

先按同机位放大看最差的实渲，再选下面适用的一项。保留修改前的相机、姿态、表情和灯光，另存试验稿。只在目标角度、相邻角度和已认可正面同时过关时保留改动。

## 整张脸都不像 / Registration

Find a reliable front, both profiles and intermediate angles. Check the ear relative to the eye and the instant the nose crosses the far cheek. A video can speed up, reverse or change identity. Leave some intermediate frames out of fitting. Compare at the same eye height and head scale. Test framing, roll and focal length before changing facial proportions. Use orthographic for a flat design if it matches, then verify with the target lens. Never warp the reference to improve a score.

把参考和渲染半透明叠在一起。沿不同高度对照左右外缘，再从上往下看头顶。若鼻尖和下巴都准，脸还是显大，先看后脑、发髻、鬓角与耳朵露出的面积。隐藏头发再看脸，切换中性灰模与最终材质。灰模中同样存在的坑，优先查截面、法线和重叠面。只在着色后出现的竖沟，查描边、局部遮罩和高光。

## 正侧好，斜面差 / Cross sections

At the brow, eyes, cheek, lips and lower jaw, sketch horizontal sections. Mark the front midpoint, outer width, temple depth and the back of the skull. Several curves can share these anchors. In a three-quarter render, the silhouette forms where the surface turns away. Bend the intermediate arc, then blend smoothly into neighbouring heights. Keep the centre profile and approved front width as constraints. Use different arc shapes for the lids, cheek and jaw. Keep nose and lip relief narrow enough to avoid a ridge beside the mouth.

典型失败是远眼一贴脸边就把颧骨推出来。先画出远眼尾到太阳穴之间应留的空间，调整眼尾后方的弧度，保留眼距。再顺着眼下、面颊、嘴角外侧到下巴检查。局部编辑要限制前后范围，避免把背面的点带进去。斜面、另一侧斜面和略低机位都要回看。参考中有真实的不对称时保留它。

## 眼睛空、瞪、飘 / Gaze and lids

Pin the upper and lower lid contours and a shared closing line to the actual face surface. Follow its curvature with the sclera, iris, lash and crease layers. For an existing eyeball rig keep its rotation centre, gaze controls and lid contact. Carry related rest geometry and corresponding expression shapes through the same spatial edit. Inspect the visible iris, both wedges of white, pupil direction, and whether the far lashes cross the silhouette. Compare the frames immediately before and after a bad angle. Do not silently point both eyes at the camera.

先看眼皮压住瞳孔多少，左右眼是否在看同一个目标，再加高光。上睑阴影、眼白的暖灰、虹膜下沿透亮与一个小亮点适用于淡彩插画，颜色和亮点数量服从原图。半闭眼、单眼眨、低头抬眼、微笑张嘴都试一下。留意闭眼时多一道悬空眼线、笑时下睑穿插和高光露到眼外。

## 头发与耳朵 / Hair and overlap

Build scalp coverage and large flows from part to tie before comb strokes. Anchor roots and ear seams. Check the helix, inner bowl, rear thickness and how much hair actually covers the ear. When fitting many outlines, smooth and limit a single shared spatial displacement field. Reduce unreliable directions. Test a weaker fit if buns flatten or a new ridge appears. Carry accessory mounts with the surface and protect the rigid shape of petals, pins or beads. Add loose strands last and inspect both sides of each ornament.

## 肤色和动起来的效果 / Finish and motion

对照参考的眉心、眼下、面颊、鼻翼、下唇、耳下和颏下。若额头已准，只调差异部位。色层跟随模型，局部光影可单独减弱。耳下深影可能显脏，宽亮带在侧面可能像凹陷。颏下投影只落在需要的颈部区域。逐层开关，回到同一镜头验证。

For the static pass lock the pose and expression, and sample evaluated head meshes and their world matrices as only the camera moves. Unexpected geometry changes can reveal an old corrective or an accidental dependency. Do this on matched evaluation settings. Screen-space strokes, adaptive tessellation, view-dependent material effects and deliberate facial animation need separate interpretation.

Compare a clip synchronized to the useful reference interval, then a separate constant-speed orbit including the loop seam. Also turn the head and neck against a fixed camera. If static geometry still fails, try a small local correction driven by viewing direction in head space. For perspective use the normalized vector from head pivot to camera. For orthographic use the direction opposite camera forward. Transform using the inverse evaluated head rotation, exclude scale, blend smoothly and decay to zero at the approved front. Check the same relative view after rotating the character, expression combinations and a complete turn with the correction off/on. Avoid an angle-indexed replacement face.

Further reading on [far eye and cheek shapes](https://gamemakers.jp/article/2025_05_22_103962/) and [view-dependent corrections](https://cgworld.jp/article/202410-cedec-imas.html). These examples are optional. Keep the simplest result that holds up in motion.
