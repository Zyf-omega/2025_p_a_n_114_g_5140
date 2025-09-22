import cv2, os

img_dir = '/data2/linye/project/yolov_BDD100K/BDD100K_640/images/100k/train'
lab_dir = '/data2/linye/project/yolov_BDD100K/BDD100K_640/labels/100k/train'
fn = '0a0eebd9-9f8ba3ef.jpg'  # 改成你数据里存在的文件名
stem = os.path.splitext(fn)[0]

im = cv2.imread(os.path.join(img_dir, fn))
H, W = im.shape[:2]
for line in open(os.path.join(lab_dir, f'{stem}.txt')):
    cls, xc, yc, w, h = map(float, line.split())
    x1 = int((xc - w/2) * W); y1 = int((yc - h/2) * H)
    x2 = int((xc + w/2) * W); y2 = int((yc + h/2) * H)
    cv2.rectangle(im, (x1,y1), (x2,y2), (0,255,0), 2)
cv2.imwrite('/data2/linye/project/yolov_BDD100K/debug_vis.jpg', im)
print('saved debug_vis.jpg')