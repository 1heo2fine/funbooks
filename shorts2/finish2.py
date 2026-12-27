"""captions + final mix for the numbers story. python3 finish2.py captions|video"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
H = os.path.dirname(os.path.abspath(__file__)); W = H + '/work'
K = 1.1  # voice speed-up
S = [0, 1.103, 3.603, 5.844, 8.021, 9.493, 10.914, 12.266, 14.385, 16.254, 19.209, 21.530, 23.009, 24.328, 26.335, 28.167, 29.963, 31.376, 33.417, 35.437, 36.265, 38.075, 40.011, 40.890, 44.010, 45.403, 47.279, 49.723, 50.753, 52.274, 54.527, 56.870, 58.497, 60.171, 63.040, 64.516, 67.920, 69.542, 71.123, 72.480, 74.622, 76.425, 78.943, 80.813]
E_ = [0.914, 3.084, 5.270, 7.397, 9.049, 10.605, 11.550, 13.937, 15.866, 18.490, 21.128, 22.556, 23.75, 25.887, 27.612, 29.586, 30.775, 32.928, 34.920, 35.910, 37.472, 39.43, 40.605, 43.395, 45.044, 46.891, 49.321, 50.346, 51.850, 54.195, 56.399, 57.934, 59.795, 62.571, 64.124, 67.365, 69.091, 70.674, 72.095, 74.292, 75.952, 78.530, 80.300, 82.05]
T = ["In this town,", "everyone has a number above their head.", "It shows how many people you've helped.", "Except mine is blank.", "Nobody helps me.", "Not one person.", "Not ever.",
     "The baker's number is forty-two.", "The mayor's is three hundred.", "He brags about it at every town meeting.", "Then I found the old man by the fence.", "His number was one.", "Just one.",
     "I helped him carry his boxes.", "My number stayed blank.", "I helped him sweep his porch.", "Still blank.", "I helped a kid find his dog.", "I helped the baker fix his oven.", "Nothing.", "Not a single number.",
     "So I stopped helping.", "For a week,", "I just watched the numbers go up for everyone else.", "Then the lights went out.", "The whole town went dark.", "And everyone's numbers started dropping.", "Fast.",
     "People were screaming.", "The mayor's three hundred was falling.", "The baker's forty-two was falling.", "Nobody knew why.", "I ran to the old man.", "He was the only one still standing calm.",
     "He looked at me and said...", "They never counted the ones who help in the dark.", "Then he raised his hand.", "And my number appeared.", "It wasn't zero.", "It was every number in town.", "Every single one.",
     "Because every person I ever helped...", "had been helping me back.", "I just never saw it."]
assert len(S) == len(E_) == len(T)

def ts(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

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

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    with open(W + '/captions.ass', 'w') as f:
        f.write(hdr)
        for a, b, w in ev:
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},W,,0,0,0,,{{\\an5\\pos(540,1240)\\fscx85\\fscy85\\t(0,80,\\fscx100\\fscy100)}}{w.replace('...', '…')}\n")
    print(len(ev), 'caption words')

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)

def video():
    from scene2 import TIMES, NS
    parts = []
    for i in range(NS):
        n = len([f for f in os.listdir(H + '/frames') if f.startswith(f'shot{i + 1:02d}_')])
        need = round((TIMES[i + 1] - TIMES[i]) * 30); need += need % 2
        assert n == need // 2, f'shot {i + 1}: {n} frames, expected {need // 2}'
        out = f'{W}/part{i + 1:02d}.mp4'
        sh(f"ffmpeg -loglevel error -y -framerate 15 -pattern_type glob -i '{H}/frames/shot{i + 1:02d}_*.jpg' -vf 'fps=30,scale=1080:1920:flags=lanczos,format=yuv420p' -c:v libx264 -crf 14 -preset fast {out}")
        parts.append(out)
    with open(W + '/list.txt', 'w') as f:
        for p in parts: f.write(f"file '{p}'\n")
    sh(f"ffmpeg -loglevel error -y -f concat -safe 0 -i {W}/list.txt -c copy {W}/silent.mp4")
    # Temporex "numbers" as light bed, ducked under the voice
    flt = ("[2:a]atrim=0:76,asetpts=PTS-STARTPTS,afade=t=in:d=1.2,afade=t=out:st=72:d=2.5,volume=0.22[m];"
           "[1:a]asplit[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=10:attack=12:release=400[d];"
           "[v][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    sh(f"cd {W} && ffmpeg -loglevel error -y -i silent.mp4 -i vo_fast.mp3 -i music.mp3 -filter_complex \"{flt}\" -vf \"ass=captions.ass\" "
       f"-map 0:v -map '[a]' -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {H}/final.mp4")
    print('final.mp4 done')

if __name__ == '__main__':
    {'captions': captions, 'video': video}[sys.argv[1]]()
