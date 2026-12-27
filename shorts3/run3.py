import sys, os
sys.path.insert(0, '/home/user/funbooks/shorts3')
import lib3                       # patches lib2.Char
from lib2 import *
sys.path.insert(0, '/home/user/funbooks/shorts2')
import scene2
H = os.path.dirname(os.path.abspath(__file__)); PREV = H + '/preview'; os.makedirs(PREV, exist_ok=True)

def cast(mood_cycle=('smile', 'laugh', 'shock', 'sad')):
    clear(); reset(); town()
    chars = [me(), baker(), mayor(), oldman(), kid()] + [npc(i) for i in (3, 8, 12, 15, 21)]
    for i, ch in enumerate(chars):
        x = -7.6 + (i % 5) * 3.8; y = 0 if i < 5 else 6.0
        ch.idle(0, 2, (x, y, 0), 0.0); ch.set_face(mood_cycle[i % 4])
    cam((0, -8.8, 4.2), (0, 2.8, 1.8), 24)
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = 1280, 720; sc.cycles.samples = 24
    sc.frame_set(0); sc.render.filepath = PREV + '/cast.jpg'; bpy.ops.render.render(write_still=True)

def closeup(name, fn, mood='smile', dist=4.2):
    clear(); reset(); town(); ch = fn(); ch.idle(0, 2, (0, 0, 0), R(-18)); ch.set_face(mood)
    cam((1.4, -dist, 2.8), (0, 0, 2.5), 45)
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = 720, 720; sc.cycles.samples = 32
    sc.frame_set(0); sc.render.filepath = PREV + f'/{name}.jpg'; bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'cast': cast()
    elif mode == 'close':
        closeup('c_me', me, 'laugh'); closeup('c_baker', baker, 'smile'); closeup('c_mayor', mayor, 'shock'); closeup('c_old', oldman, 'smile')
    elif mode == 'shots':
        scene2.PREV = PREV + '/s'; scene2.OUT = H + '/frames'
        for s in [int(a) for a in sys.argv[2:]]: scene2.run(s, True)
