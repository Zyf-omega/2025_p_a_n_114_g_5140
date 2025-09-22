import os, glob, cv2

src_train = '/data2/linye/project/yolov8_bdd100k/BDD100K/images/100k/test'
src_val   = '/data2/linye/project/yolov8_bdd100k/BDD100K/images/100k/val'
dst_train = '/data2/linye/project/yolov_BDD100K/BDD100K_640/images/100k/test'
dst_val   = '/data2/linye/project/yolov_BDD100K/BDD100K_640/images/100k/val'

for src, dst in [(src_train, dst_train)]:
    os.makedirs(dst, exist_ok=True)
    for p in glob.glob(os.path.join(src, '*.jpg')):
        im = cv2.imread(p)
        if im is None:
            continue
        imr = cv2.resize(im, (640, 640), interpolation=cv2.INTER_LINEAR)
        cv2.imwrite(os.path.join(dst, os.path.basename(p)), imr)
print('done')