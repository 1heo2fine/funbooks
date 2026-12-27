"""captions + final mix (30 fps, Temporex bed). python3 finish4.py captions|video"""
import os, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__)); W = H + '/work'; K = 1.1
S = [0,1.136,4.720,5.994,7.635,10.315,12.289,15.432,18.027,18.985,20.150,21.280,22.862,26.095,27.074,28.939,30.625,32.397,34.283,36.608,38.792,39.986,42.777,43.817,45.120,46.887,49.407,50.912,52.560,54.417,55.834,57.468,60.095,61.089,62.801,64.302,65.336,67.233,68.052,69.611,71.164]
E_ = [0.878,4.040,5.318,6.940,9.931,11.890,14.851,17.649,18.677,19.686,20.623,22.308,25.442,26.790,28.581,30.209,32.099,33.719,36.277,38.275,39.696,42.247,43.487,44.850,46.337,49.102,50.706,52.036,54.098,55.466,57.030,59.820,60.858,62.245,63.809,64.912,66.654,67.780,69.227,70.766,74.109]
T = ["In this town,","everyone gets a superpower on their sixteenth birthday.","Except me.","Mine never came.","The baker can lift cars with one hand.","The mayor can read minds.","The kids at school can run faster than cars.","I'm the only one in town with no power.","No flight.","No strength.","Nothing.","So I just watched.","For years, I watched everyone else be special.","Then one day,","the baker grabbed my shoulder.","And his power vanished.","He couldn't lift a car anymore.","He couldn't even lift a chair.","The mayor shook my hand at town hall.","And he couldn't read minds anymore.","One by one,","everyone who touched me lost their power.","I panicked.","I hid in my house.","I didn't touch anyone.","But then the whole town showed up at my door.","Angry. Scared.","Demanding answers.","The baker pushed through the crowd.","He looked at me and said...","We know what you are.","You're not missing a power. You're the power.","You take them.","And you give them back.","He held out his hand.","I touched it.","And his power came back.","Turns out,","I wasn't powerless.","I was the battery.","And the whole town had been running on me without knowing it."]
assert len(S) == len(E_) == len(T) == 41
def ts(t): return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

def captions():
    ev = []
    for a, b, text in zip(S, E_, T):
        a, b = a / K, b / K; words = text.split(); wt = [len(w) + 2 for w in words]; tot = sum(wt); t = a
        for j, (w, k) in enumerate(zip(words, wt)):
            d = (b - a) * k / tot; ev.append((t, (b + 0.1) if j == len(words) - 1 else t + d, w.upper())); t += d
    hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: W,DejaVu Sans,122,&H0000F0FF,&H0000F0FF,&H00101010,&H00000000,-1,0,0,0,100,100,0,0,1,10,3,5,40,40,0,1
Style: Hook,DejaVu Sans,86,&H00FFFFFF,&H00FFFFFF,&H00B02020,&H00000000,-1,0,0,0,100,100,0,0,1,12,4,8,40,40,150,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    with open(W + '/captions.ass', 'w') as f:
        f.write(hdr)
        # hook headline for the first seconds (on-screen from frame 1)
        f.write(f"Dialogue: 1,{ts(0)},{ts(3.9)},Hook,,0,0,0,,{{\\fad(0,250)\\t(0,120,\\fscx108\\fscy108)\\t(120,260,\\fscx100\\fscy100)}}EVERYONE GETS\\NA SUPERPOWER\\N{{\\c&H0000F0FF&}}EXCEPT ME…\n")
        for a, b, w in ev:
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},W,,0,0,0,,{{\\an5\\pos(540,1240)\\fscx85\\fscy85\\t(0,80,\\fscx100\\fscy100)}}{w.replace('...', '…')}\n")
    print(len(ev), 'caption words')

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)

def video():
    sys.path.insert(0, H); os.environ.setdefault('RX', '432')
    import importlib.util
    ST = [0.0, 0.95, 2.2, 4.0, 5.9, 7.5, 10.2, 12.2, 15.3, 17.9, 18.9, 20.1, 21.2, 22.8, 26.0, 27.0, 28.9, 30.5, 32.3, 34.2, 36.5, 38.7, 40.0, 42.7, 43.75, 45.0, 46.8, 49.3, 50.8, 52.5, 54.3, 55.7, 57.4, 60.0, 61.0, 62.7, 64.2, 65.3, 67.1, 68.0, 69.5, 71.1]
    TIMES = [0.0] + [t / K - 0.1 for t in ST[1:]] + [74.11 / K]; NS = len(ST); parts = []
    for i in range(NS):
        n = len([f for f in os.listdir(H + '/frames') if f.startswith(f'shot{i + 1:02d}_')])
        need = round((TIMES[i + 1] - TIMES[i]) * 30); need += need % 2
        assert n == need, f'shot {i + 1}: {n} frames, expected {need}'
        out = f'{W}/part{i + 1:02d}.mp4'
        sh(f"ffmpeg -loglevel error -y -framerate 30 -pattern_type glob -i '{H}/frames/shot{i + 1:02d}_*.jpg' -vf 'scale=1080:1920:flags=lanczos,format=yuv420p' -r 30 -c:v libx264 -crf 15 -preset veryfast {out}")
        parts.append(out)
    if NS:
        with open(W + '/list.txt', 'w') as f:
            for p in parts: f.write(f"file '{p}'\n")
        sh(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {W}/list.txt -c copy {W}/silent.mp4")
    flt = ("[2:a]atrim=0:70,asetpts=PTS-STARTPTS,afade=t=in:d=1.0,afade=t=out:st=64:d=3,volume=0.22[m];"
           "[1:a]asplit[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=10:attack=12:release=400[d];"
           "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    sh(f"cd {W} && ffmpeg -loglevel error -y -i silent.mp4 -i vo_fast.mp3 -i music.mp3 -filter_complex \"{flt}\" -vf \"ass=captions.ass\" "
       f"-map 0:v -map '[a]' -r 30 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {H}/final.mp4")
    print('final.mp4 done')

if __name__ == '__main__': {'captions': captions, 'video': video}[sys.argv[1]]()
