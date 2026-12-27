"""captions + stitch + Temporex mix, TRUE 60 fps.  python3 finish5.py captions|video"""
import os, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__)); W = H + '/work'
CH = [(3.40, 5.77), (10.66, 13.05), (16.88, 19.25), (22.95, 25.25), (66.92, 69.40)]
SEG = []; p = 0
for a, b in CH: SEG += [(p, a, 1.4), (a, b, 1.6)]; p = b
SEG.append((p, 72.9078, 1.4))
def nt(t):
    c = 0
    for a, b, s in SEG:
        if t <= b: return c + (t - a) / s
        c += (b - a) / s
    return c
BEATS = [[2.59, 2.85, 3.11, 3.35, 3.59], [7.57, 7.83, 8.09, 8.34, 8.6], [11.79, 12.07, 12.34, 12.58, 12.84], [15.92, 16.19, 16.44, 16.68, 16.94], [47.16, 47.42, 47.68, 47.95, 48.21]]
# (orig start, orig end, text)  -- original-timeline seconds of the uploaded voice-over
LINES = [(0.07, 0.90, "In this town,"), (1.14, 3.22, "everyone's power comes from training."), (5.99, 6.65, "Except me."), (7.05, 8.19, "I don't train at all."),
 (8.71, 10.53, "The baker trains every morning."), (13.21, 14.65, "His power is fire."), (15.10, 16.75, "The mayor trains every night."), (19.39, 20.91, "His power is time."),
 (21.37, 22.83, "The kids train at school."), (25.39, 26.97, "Their power is speed."), (27.40, 27.80, "Me?"), (28.23, 29.54, "I just sit on my porch."),
 (29.87, 30.68, "No training."), (30.76, 31.52, "No huss."), (31.63, 32.37, "No power."), (32.78, 33.82, "People laugh at me."), (34.03, 34.99, "Say I'm lazy."),
 (35.25, 36.76, "Say I'll never be anything."), (37.27, 39.41, "Then the town's power machine broke."), (39.73, 41.61, "The one that gives everyone their power."),
 (41.96, 44.11, "It started draining everyone's strength."), (44.47, 45.86, "The baker's fire went out."), (46.13, 47.62, "The mayor's time stopped."), (47.90, 49.11, "The kids couldn't run."),
 (49.59, 50.92, "I walked up to the machine."), (51.26, 52.11, "I didn't train."), (52.34, 53.14, "I didn't huss."), (53.48, 55.06, "I just placed my hand on it."), (55.46, 56.28, "And it stopped."),
 (56.70, 57.28, "Turns out,"), (57.52, 59.28, "the machine didn't run on training."), (59.64, 60.93, "It ran on rest."), (61.26, 64.21, "And I was the only one in town who knew how to do nothing."),
 (64.64, 65.23, "So I sat there."), (65.92, 66.76, "Doing nothing."), (69.58, 70.68, "And one by one,"), (70.99, 72.80, "everyone's powers came back.")]
def ts(t): return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
def captions():
    ev = []
    for a, b, text in LINES:
        a, b = nt(a), nt(b); ws = text.split(); wt = [len(w) + 2 for w in ws]; tot = sum(wt); t = a
        for j, (w, k) in enumerate(zip(ws, wt)):
            d = (b - a) * k / tot; ev.append((t, (b + 0.08) if j == len(ws) - 1 else t + d, w.upper())); t += d
    for bs in BEATS:                       # one caption per "huss", locked to the audio beats
        for j, t in enumerate(bs): ev.append((t - 0.06, (bs[j + 1] - 0.06) if j < 4 else t + 0.3, 'HUSS!'))
    ev.sort()
    hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: W,DejaVu Sans,122,&H0000F0FF,&H0000F0FF,&H00101010,&H00000000,-1,0,0,0,100,100,0,0,1,10,3,5,40,40,0,1
Style: Hot,DejaVu Sans,150,&H003C3CFF,&H003C3CFF,&H00FFFFFF,&H00000000,-1,0,0,0,100,100,0,0,1,10,3,5,40,40,0,1
Style: Hook,DejaVu Sans,84,&H00FFFFFF,&H00FFFFFF,&H00B02020,&H00000000,-1,0,0,0,100,100,0,0,1,12,4,8,40,40,150,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    with open(W + '/captions.ass', 'w') as f:
        f.write(hdr)
        f.write(f"Dialogue: 1,{ts(0)},{ts(3.9)},Hook,,0,0,0,,{{\\fad(0,250)}}EVERYONE'S POWER\\NCOMES FROM TRAINING\\N{{\\c&H0000F0FF&}}EXCEPT ME…\n")
        for a, b, w in ev:
            sty = 'Hot' if w == 'HUSS!' else 'W'
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},{sty},,0,0,0,,{{\\an5\\pos(540,1240)\\fscx80\\fscy80\\t(0,70,\\fscx100\\fscy100)}}{w}\n")
    print(len(ev), 'caption events')
def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
def video():
    sys.path.insert(0, H); os.environ['RX'] = '432'
    import re
    src = open(H + '/scene5.py').read()
    ST = eval(re.search(r'^ST = (\[.*?\])', src, re.M).group(1)); DUR = 51.05
    F = [2 * round(t * 15) for t in ST] + [2 * round(DUR * 15)]; parts = []
    for i in range(len(ST)):
        n = 2 * (F[i + 1] - F[i]); have = len([x for x in os.listdir(H + '/frames') if x.startswith(f'shot{i + 1:02d}_')])
        assert have == n, f'shot {i + 1}: {have} frames, expected {n}'
        out = f'{W}/part{i + 1:02d}.mp4'
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(f'{H}/frames/shot{i + 1:02d}_{n - 1:04d}.jpg'):
            sh(f"ffmpeg -loglevel error -y -framerate 60 -pattern_type glob -i '{H}/frames/shot{i + 1:02d}_*.jpg' -vf 'scale=1080:1920:flags=lanczos,format=yuv420p' -r 60 -c:v libx264 -crf 15 -preset veryfast -g 60 {out}")
        parts.append(out)
    with open(W + '/list.txt', 'w') as f:
        for p_ in parts: f.write(f"file '{p_}'\n")
    sh(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {W}/list.txt -c copy {W}/silent.mp4")
    flt = ("[2:a]atrim=0:52,asetpts=PTS-STARTPTS,afade=t=in:d=1.0,afade=t=out:st=47:d=3.5,volume=0.22[m];"
           "[1:a]asplit[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=10:attack=12:release=400[d];"
           "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    sh(f"cd {W} && ffmpeg -loglevel error -y -i silent.mp4 -i vo5.mp3 -i music.mp3 -filter_complex \"{flt}\" -vf \"ass=captions.ass\" "
       f"-map 0:v -map '[a]' -r 60 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {H}/final.mp4")
    print('final.mp4 done')
if __name__ == '__main__': {'captions': captions, 'video': video}[sys.argv[1]]()
