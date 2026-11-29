# בונה את "דוגמה - זוויות צילום.mp4": כותרת פתיחה, ואז 6 זוויות צילום, כל אחת עם תמונה בתנועה עדינה,
# שם הזווית והסבר קצר, מעבר רך ביניהן ומוזיקה ברקע.
# התמונות של הזוויות: תמונות-דוגמאות/זווית-1..6.jpg. הטקסטים: קבצי PNG (נוצרו בגופן Heebo).
# שימוש: python סרטון-זוויות-צילום.py <תיקיית הטקסטים> <קובץ מוזיקה>
# כל קטע נבנה לבד (כדי לא לחנוק את הזיכרון), ואז מחברים את הקטעים עם מעבר רך ומוזיקה.
import os, subprocess, sys, imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'תמונות-דוגמאות')
TXT = sys.argv[1]
MUSIC = sys.argv[2]
OUT = os.path.join(HERE, 'דוגמה - זוויות צילום.mp4')
TMP = os.path.join(TXT, 'parts')
os.makedirs(TMP, exist_ok=True)

T0, T, X, FPS = 3.5, 4.0, 0.6, 30
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-threads', '2', '-r', str(FPS)]

def run(args):
    subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y'] + args, check=True)

# פתיחה: התמונה המלאה של 6 הזוויות, כהה ובזום איטי, והכותרת עליה
run(['-loop', '1', '-i', os.path.join(IMG, 'סוגי שוטים_ ילדה קוראת בפארק.png'), '-loop', '1', '-i', os.path.join(TXT, 'title.png'),
     '-filter_complex', f"[0:v]scale=1920:1280,crop=1920:1080,zoompan=z='1+0.04*on/{int(T0*FPS)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps={FPS},"
                        f"boxblur=12,eq=brightness=-0.35[bg];[bg][1:v]overlay=(W-w)/2:(H-h)/2,setsar=1[v]",
     '-map', '[v]', '-t', str(T0)] + ENC + [os.path.join(TMP, 'p0.mp4')])

for i in range(1, 7):
    run(['-f', 'lavfi', '-i', f'color=c=0xF2F8FB:s=1920x1080:r={FPS}',
         '-loop', '1', '-i', os.path.join(IMG, f'זווית-{i}.jpg'), '-loop', '1', '-i', os.path.join(TXT, f'angle-{i}.png'),
         '-filter_complex', f"[1:v]scale=1800:1440,zoompan=z='1+0.06*on/{int(T*FPS)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=900x720:fps={FPS},"
                            f"pad=924:744:12:12:white[p];[0:v][p]overlay=110:168[b];[b][2:v]overlay=1020:270,setsar=1[v]",
         '-map', '[v]', '-t', str(T)] + ENC + [os.path.join(TMP, f'p{i}.mp4')])

# חיבור: מעבר רך בין הקטעים, שניים בכל פעם (כדי לחסוך בזיכרון)
prev, off = os.path.join(TMP, 'p0.mp4'), T0 - X
for i in range(1, 7):
    nxt = os.path.join(TMP, f'j{i}.mp4')
    run(['-threads', '1', '-i', prev, '-threads', '1', '-i', os.path.join(TMP, f'p{i}.mp4'),
         '-filter_complex', f"[0:v][1:v]xfade=transition=fade:duration={X}:offset={off:.2f}[v]", '-map', '[v]'] + ENC + [nxt])
    prev, off = nxt, off + T - X
total = off + X
# דעיכה בסוף, ומוזיקה ברקע
run(['-i', prev, '-i', MUSIC, '-filter_complex',
     f"[0:v]fade=t=out:st={total-0.8:.2f}:d=0.8[v];[1:a]atrim=0:{total:.2f},afade=t=in:d=0.6,afade=t=out:st={total-2:.2f}:d=2,volume=0.8[a]",
     '-map', '[v]', '-map', '[a]'] + ENC + ['-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT])
print('built', OUT, round(total, 1), 'sec')
