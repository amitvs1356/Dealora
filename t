[0;1;32m●[0m reelsutra.service - ReelSutra Gunicorn
     Loaded: loaded (/etc/systemd/system/reelsutra.service; enabled; vendor preset: enabled)
    Drop-In: /etc/systemd/system/reelsutra.service.d
             └─10-yt.conf, 15-ffmpeg-env.conf, 16-base-url.conf, 17-ffmpeg-report.conf, 18-ytdlp.conf, 20-nice.conf, 20-run-wrapper.conf, 25-bind-override.conf, 35-gunicorn.conf, 40-cpu-cap.conf, 90-fs.conf
     Active: [0;1;32mactive (running)[0m since Sat 2025-09-20 04:13:15 IST; 3min 22s ago
    Process: 1262123 ExecStartPre=/bin/sh -c command -v fuser >/dev/null 2>&1 && fuser -k 3000/tcp || true (code=exited, status=0/SUCCESS)
   Main PID: 1262125 (gunicorn)
      Tasks: 7 (limit: 19139)
     Memory: 41.3M
        CPU: 375ms
     CGroup: /system.slice/reelsutra.service
             ├─1262125 /root/reelsutra_pro/venv/bin/python /root/reelsutra_pro/venv/bin/gunicorn app:app -w 2 --threads 8 -b 0.0.0.0:3000 --timeout 600 --graceful-timeout 90
             ├─1262126 /root/reelsutra_pro/venv/bin/python /root/reelsutra_pro/venv/bin/gunicorn app:app -w 2 --threads 8 -b 0.0.0.0:3000 --timeout 600 --graceful-timeout 90
             └─1262127 /root/reelsutra_pro/venv/bin/python /root/reelsutra_pro/venv/bin/gunicorn app:app -w 2 --threads 8 -b 0.0.0.0:3000 --timeout 600 --graceful-timeout 90

Sep 20 04:13:15 srv835259 systemd[1]: Starting ReelSutra Gunicorn...
Sep 20 04:13:15 srv835259 systemd[1]: Started ReelSutra Gunicorn.
Sep 20 04:13:15 srv835259 gunicorn[1262125]: [2025-09-20 04:13:15 +0530] [1262125] [INFO] Starting gunicorn 23.0.0
Sep 20 04:13:15 srv835259 gunicorn[1262125]: [2025-09-20 04:13:15 +0530] [1262125] [INFO] Listening at: http://0.0.0.0:3000 (1262125)
Sep 20 04:13:15 srv835259 gunicorn[1262125]: [2025-09-20 04:13:15 +0530] [1262125] [INFO] Using worker: gthread
Sep 20 04:13:15 srv835259 gunicorn[1262126]: [2025-09-20 04:13:15 +0530] [1262126] [INFO] Booting worker with pid: 1262126
Sep 20 04:13:15 srv835259 gunicorn[1262127]: [2025-09-20 04:13:15 +0530] [1262127] [INFO] Booting worker with pid: 1262127
