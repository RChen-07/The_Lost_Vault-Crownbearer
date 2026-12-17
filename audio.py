import array
import math
import random

import pygame


SAMPLE_RATE = 22050


class SoundEngine:
    """Warm stereo procedural RPG sound effects and multi-voice music synthesizer."""

    def __init__(self):
        self.enabled = False
        self.muted = False
        self.music_muted = False
        self.sounds = {}
        self.music_tracks = {}
        self.current_track = None
        self.music_channel = None

        try:
            if pygame.mixer.get_init():
                init_freq, _, init_ch = pygame.mixer.get_init()
                if init_ch != 2 or init_freq != SAMPLE_RATE:
                    pygame.mixer.quit()
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=2, buffer=1024)
            pygame.mixer.set_num_channels(16)
            self.music_channel = pygame.mixer.Channel(0)
            self.enabled = True
            self._build_sfx()
            self._build_music()
        except pygame.error:
            self.enabled = False

    # ------------------------------------------------------------------
    # Low level synthesis helpers
    # ------------------------------------------------------------------

    def _to_stereo(self, mono_floats, pan=0.0, reverb=True):
        """Convert float [-1..1] mono list to interleaved stereo int16 with subtle echo."""
        n = len(mono_floats)
        left_gain = min(1.0, 1.0 - pan * 0.45)
        right_gain = min(1.0, 1.0 + pan * 0.45)
        d1 = int(SAMPLE_RATE * 0.055)
        d2 = int(SAMPLE_RATE * 0.115)

        out = array.array("h")
        for i in range(n):
            s = mono_floats[i]
            l_val = s * left_gain
            r_val = s * right_gain
            if reverb:
                if i >= d1:
                    l_val += mono_floats[i - d1] * 0.20
                if i >= d2:
                    r_val += mono_floats[i - d2] * 0.18
            l_val = math.tanh(l_val * 1.05)
            r_val = math.tanh(r_val * 1.05)
            out.append(max(-32767, min(32767, int(max(-1.0, min(1.0, l_val)) * 32767))))
            out.append(max(-32767, min(32767, int(max(-1.0, min(1.0, r_val)) * 32767))))
        return out

    def _lowpass(self, samples, alpha=0.28):
        out = [0.0] * len(samples)
        prev = 0.0
        for i, s in enumerate(samples):
            prev = prev + alpha * (s - prev)
            out[i] = prev
        return out

    def _tone_mono(
        self,
        freq_start,
        freq_end,
        duration,
        wave="sine",
        volume=0.32,
        attack=0.01,
        decay=0.06,
        lp=0.35,
        detune=0.0,
        vibrato=0.0,
        vib_rate=5.2,
    ):
        """Render one note with a smooth envelope, optional vibrato and detuned chorus."""
        n = max(1, int(SAMPLE_RATE * duration))
        samples = [0.0] * n
        phase = 0.0
        phase2 = 0.0
        two_pi = 2.0 * math.pi
        decay_tau = max(0.04, duration * 0.55) if wave in ("pluck", "bell", "piano") else None

        for i in range(n):
            t = i / n
            elapsed = i / SAMPLE_RATE
            freq = freq_start + (freq_end - freq_start) * t
            if vibrato:
                depth = vibrato * min(1.0, elapsed / 0.12)
                freq *= 1.0 + depth * math.sin(two_pi * vib_rate * elapsed)
            phase += (two_pi * freq) / SAMPLE_RATE
            if detune:
                phase2 += (two_pi * freq * (1.0 + detune)) / SAMPLE_RATE

            if wave == "sine":
                val = math.sin(phase)
            elif wave == "triangle":
                val = 2.0 * abs(2.0 * ((phase / two_pi) % 1.0) - 1.0) - 1.0
            elif wave == "pluck":
                # Warm harp/lute/piano with decaying overtones
                val = (
                    0.66 * math.sin(phase)
                    + 0.22 * math.sin(phase * 2.0) * math.exp(-3.2 * elapsed)
                    + 0.10 * math.sin(phase * 3.0) * math.exp(-6.0 * elapsed)
                    + 0.05 * math.sin(phase * 4.02) * math.exp(-9.0 * elapsed)
                )
            elif wave == "bell":
                val = (
                    0.55 * math.sin(phase)
                    + 0.28 * math.sin(phase * 2.76) * math.exp(-2.6 * elapsed)
                    + 0.16 * math.sin(phase * 5.4) * math.exp(-4.5 * elapsed)
                )
            elif wave == "pad":
                # Lush bowed-string ensemble: detuned saws softened by filter
                s1 = 2.0 * ((phase / two_pi) % 1.0) - 1.0
                s2 = 2.0 * (((phase + 0.9) / two_pi) % 1.0) - 1.0
                val = 0.42 * math.sin(phase) + 0.26 * s1 + 0.22 * s2 + 0.10 * math.sin(phase * 2.0)
            elif wave == "choir":
                val = (
                    0.55 * math.sin(phase)
                    + 0.25 * math.sin(phase * 2.0)
                    + 0.12 * math.sin(phase * 3.0)
                    + 0.08 * math.sin(phase * 0.5)
                ) * (1.0 + 0.12 * math.sin(two_pi * 0.9 * elapsed))
            elif wave == "flute":
                val = 0.80 * math.sin(phase) + 0.16 * math.sin(phase * 2.0) + 0.04 * math.sin(phase * 3.0)
            elif wave == "square":
                val = 0.55 if math.sin(phase) >= 0 else -0.55
            elif wave == "saw":
                val = 2.0 * ((phase / two_pi) % 1.0) - 1.0
            elif wave == "noise":
                val = random.uniform(-1.0, 1.0)
            else:
                val = math.sin(phase)

            if detune and wave in ("pad", "choir", "flute"):
                if wave == "flute":
                    val = 0.75 * val + 0.25 * math.sin(phase2)
                else:
                    val = 0.82 * val + 0.18 * math.sin(phase2)

            env = 1.0
            rem = (n - i) / SAMPLE_RATE
            if attack > 0 and elapsed < attack:
                env *= elapsed / attack
            if decay > 0 and rem < decay:
                env *= rem / decay
            if decay_tau is not None:
                env *= math.exp(-elapsed / decay_tau)
            elif wave in ("pad", "choir", "flute"):
                # Gentle swell in the middle for sustained instruments
                env *= 0.82 + 0.18 * math.sin(math.pi * t)
            else:
                env *= max(0.0, 1.0 - 0.4 * t)
            samples[i] = val * volume * env

        if lp < 1.0:
            samples = self._lowpass(samples, lp)
        return samples

    def _mix_mono(self, layers):
        max_len = max(len(l) for l in layers)
        out = [0.0] * max_len
        for layer in layers:
            for i, v in enumerate(layer):
                out[i] += v
        return out

    def _seq_mono(self, notes, wave="pluck", volume=0.28, lp=0.45):
        out = []
        for f1, f2, dur in notes:
            if f1 <= 0:
                out.extend([0.0] * max(1, int(SAMPLE_RATE * dur)))
            else:
                out.extend(
                    self._tone_mono(
                        f1,
                        f2,
                        dur,
                        wave=wave,
                        volume=volume,
                        attack=0.006,
                        decay=min(0.05, dur * 0.45),
                        lp=lp,
                        vibrato=0.004 if wave == "flute" else 0.0,
                    )
                )
        return out

    def _make_sound(self, mono_floats, pan=0.0, reverb=True):
        return pygame.mixer.Sound(buffer=self._to_stereo(mono_floats, pan=pan, reverb=reverb).tobytes())

    # ------------------------------------------------------------------
    # Sound effects
    # ------------------------------------------------------------------

    def _build_sfx(self):
        self.sounds["ui_move"] = self._make_sound(self._tone_mono(540, 660, 0.045, "sine", 0.18, 0.004, 0.02), reverb=False)
        self.sounds["ui_select"] = self._make_sound(self._seq_mono([(523, 523, 0.05), (784, 784, 0.09)], "pluck", 0.24))
        self.sounds["step"] = self._make_sound(self._tone_mono(135, 75, 0.04, "noise", 0.07, 0.002, 0.025, lp=0.25), reverb=False)
        self.sounds["dash"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(380, 130, 0.16, "noise", 0.20, 0.005, 0.08, lp=0.35),
                self._tone_mono(440, 210, 0.14, "pluck", 0.18, 0.005, 0.07),
            ])
        )
        self.sounds["slash"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(950, 180, 0.14, "noise", 0.24, 0.003, 0.08, lp=0.45),
                self._tone_mono(520, 160, 0.13, "saw", 0.20, 0.003, 0.07, lp=0.32),
            ])
        )
        self.sounds["bow"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(720, 280, 0.12, "pluck", 0.28, 0.002, 0.06),
                self._tone_mono(1100, 400, 0.08, "noise", 0.12, 0.002, 0.05, lp=0.4),
            ])
        )
        self.sounds["fire"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(240, 90, 0.28, "noise", 0.26, 0.01, 0.14, lp=0.28),
                self._tone_mono(340, 125, 0.26, "saw", 0.20, 0.01, 0.12, lp=0.25),
            ])
        )
        self.sounds["frost"] = self._make_sound(
            self._mix_mono([
                self._seq_mono([(880, 1320, 0.09), (1175, 1760, 0.14)], "bell", 0.20),
                self._tone_mono(600, 1500, 0.26, "noise", 0.14, 0.004, 0.16, lp=0.30),
            ])
        )
        self.sounds["heal"] = self._make_sound(
            self._seq_mono([(523, 523, 0.08), (659, 659, 0.08), (784, 784, 0.10), (1046, 1046, 0.18)], "pluck", 0.26)
        )
        self.sounds["shield"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(280, 420, 0.18, "pluck", 0.25, 0.01, 0.09),
                self._tone_mono(560, 700, 0.16, "sine", 0.18, 0.01, 0.08),
            ])
        )
        self.sounds["shadow"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(920, 310, 0.18, "flute", 0.22, 0.004, 0.09),
                self._tone_mono(1250, 420, 0.15, "noise", 0.12, 0.003, 0.08, lp=0.38),
            ])
        )
        self.sounds["crit"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(660, 140, 0.22, "saw", 0.26, 0.002, 0.10, lp=0.35),
                self._tone_mono(1046, 880, 0.14, "pluck", 0.22, 0.002, 0.08),
            ])
        )
        self.sounds["player_hurt"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(185, 75, 0.20, "saw", 0.26, 0.004, 0.10, lp=0.25),
                self._tone_mono(140, 65, 0.18, "noise", 0.18, 0.003, 0.09, lp=0.25),
            ])
        )
        self.sounds["dodge"] = self._make_sound(self._seq_mono([(440, 660, 0.07), (660, 880, 0.09)], "flute", 0.22))
        self.sounds["pickup"] = self._make_sound(self._seq_mono([(587, 587, 0.06), (880, 880, 0.12)], "pluck", 0.25))
        self.sounds["key"] = self._make_sound(self._seq_mono([(659, 659, 0.07), (880, 880, 0.07), (1175, 1175, 0.18)], "pluck", 0.26))
        self.sounds["quest"] = self._make_sound(
            self._seq_mono([(523, 523, 0.08), (659, 659, 0.08), (784, 784, 0.08), (1046, 1046, 0.12), (1318, 1318, 0.26)], "bell", 0.24)
        )
        self.sounds["npc_talk"] = self._make_sound(self._seq_mono([(392, 440, 0.06), (494, 523, 0.09)], "flute", 0.18))
        self.sounds["door_locked"] = self._make_sound(self._seq_mono([(160, 140, 0.07), (130, 110, 0.10)], "triangle", 0.22))
        self.sounds["door_open"] = self._make_sound(self._tone_mono(150, 290, 0.20, "pad", 0.24, 0.01, 0.08))
        self.sounds["level_up"] = self._make_sound(
            self._seq_mono([(523, 523, 0.09), (659, 659, 0.09), (784, 784, 0.09), (1046, 1046, 0.26)], "pluck", 0.28)
        )
        self.sounds["boss_roar"] = self._make_sound(
            self._mix_mono([
                self._tone_mono(135, 52, 0.45, "saw", 0.26, 0.02, 0.20, lp=0.22),
                self._tone_mono(90, 42, 0.45, "noise", 0.20, 0.02, 0.22, lp=0.20),
            ])
        )
        self.sounds["victory"] = self._make_sound(
            self._seq_mono([(523, 523, 0.12), (659, 659, 0.12), (784, 784, 0.12), (1046, 1046, 0.20), (784, 784, 0.12), (1046, 1046, 0.38)], "pluck", 0.28)
        )
        self.sounds["defeat"] = self._make_sound(
            self._seq_mono([(392, 370, 0.18), (349, 330, 0.18), (311, 293, 0.22), (261, 220, 0.42)], "pad", 0.26)
        )
        self.sounds["coin"] = self._make_sound(self._seq_mono([(988, 988, 0.045), (1319, 1319, 0.12)], "bell", 0.22))
        self.sounds["chest"] = self._make_sound(self._seq_mono([(392, 392, 0.07), (523, 523, 0.07), (659, 659, 0.07), (988, 988, 0.20)], "pluck", 0.26))
        self.sounds["smash"] = self._make_sound(self._tone_mono(240, 60, 0.14, "noise", 0.24, 0.002, 0.08, lp=0.30))
        self.sounds["toast"] = self._make_sound(self._seq_mono([(659, 659, 0.06), (784, 784, 0.06), (1046, 1046, 0.16)], "bell", 0.22))
        self.sounds["shop_buy"] = self._make_sound(self._seq_mono([(784, 784, 0.05), (988, 988, 0.05), (1175, 1175, 0.13)], "pluck", 0.24))
        self.sounds["bomb"] = self._make_sound(self._tone_mono(190, 45, 0.34, "noise", 0.28, 0.005, 0.18, lp=0.25))
        self.sounds["crownburst"] = self._make_sound(
            self._mix_mono([
                self._seq_mono([(523, 523, 0.07), (659, 659, 0.07), (784, 784, 0.07), (1046, 1046, 0.24)], "pluck", 0.28),
                self._tone_mono(220, 880, 0.36, "pad", 0.20, 0.01, 0.15),
            ])
        )

    # ------------------------------------------------------------------
    # Music engine
    # ------------------------------------------------------------------

    def _build_rich_track(
        self,
        step_dur,
        chords,
        arp_pattern,
        melody,
        drums=False,
        bass_wave="pad",
        lead_wave="flute",
        pad_wave="pad",
        harmony=None,
        bell_arp=False,
        intensity=1.0,
    ):
        """Render a lush multi-voice stereo track: bass, strings, arpeggio, lead, harmony, and drums."""
        n_steps = len(melody)
        total_samples = int(SAMPLE_RATE * step_dur * n_steps)
        left = [0.0] * total_samples
        right = [0.0] * total_samples

        def add_voice(buf, offset, pan, gain=1.0):
            if offset >= total_samples:
                return
            lg = min(1.0, 1.0 - pan * 0.55) * gain
            rg = min(1.0, 1.0 + pan * 0.55) * gain
            limit = min(len(buf), total_samples - offset)
            for i in range(limit):
                v = buf[i]
                left[offset + i] += v * lg
                right[offset + i] += v * rg

        # 1. Per-bar bass, chord pads and optional bell sparkle
        for bar_idx, chord in enumerate(chords):
            start = int(bar_idx * 4 * step_dur * SAMPLE_RATE)
            bar_dur = step_dur * 4
            bass_freq = chord[0] * 0.5
            add_voice(
                self._tone_mono(bass_freq, bass_freq, bar_dur, bass_wave, 0.17, 0.02, 0.10, lp=0.28, detune=0.004),
                start,
                0.0,
            )
            for c_idx, cf in enumerate(chord):
                pan = -0.4 if c_idx % 2 == 0 else 0.4
                add_voice(
                    self._tone_mono(cf, cf, bar_dur, pad_wave, 0.060, 0.14, 0.16, lp=0.26, detune=0.006, vibrato=0.002),
                    start,
                    pan,
                )
            if bell_arp:
                top = chord[-1] * 2
                add_voice(self._tone_mono(top, top, step_dur * 2.2, "bell", 0.055, 0.004, 0.14, lp=0.5), start, 0.5)
            if drums and bar_idx % 2 == 0:
                # Soft cymbal swell at the start of every other bar
                add_voice(self._tone_mono(2200, 1200, 0.42, "noise", 0.035, 0.05, 0.22, lp=0.55), start, 0.2)

        # 2. Arpeggio, melody, harmony and drum groove per step
        arp_wave = "bell" if bell_arp else "pluck"
        for s_idx in range(n_steps):
            start = int(s_idx * step_dur * SAMPLE_RATE)
            chord = chords[(s_idx // 4) % len(chords)]
            arp_deg = arp_pattern[s_idx % len(arp_pattern)]
            if arp_deg is not None:
                af = chord[arp_deg % len(chord)] * (2.0 if bell_arp else 1.0)
                add_voice(
                    self._tone_mono(af, af, step_dur * 1.45, arp_wave, 0.075, 0.005, 0.08, lp=0.5),
                    start,
                    -0.5,
                )

            mf = melody[s_idx]
            if mf > 0:
                hold_steps = 1
                k = s_idx + 1
                while k < n_steps and melody[k] == -1:
                    hold_steps += 1
                    k += 1
                note_len = step_dur * hold_steps * 0.96
                add_voice(
                    self._tone_mono(
                        mf, mf, note_len, lead_wave, 0.115,
                        attack=0.025 if lead_wave in ("flute", "choir") else 0.01,
                        decay=0.09, lp=0.45,
                        vibrato=0.005 if lead_wave == "flute" else 0.0,
                        detune=0.003 if lead_wave == "pad" else 0.0,
                    ),
                    start,
                    0.28,
                )
                # Soft octave-below string shadow for warmth
                add_voice(
                    self._tone_mono(mf * 0.5, mf * 0.5, note_len, "pad", 0.028, 0.05, 0.12, lp=0.30),
                    start,
                    -0.2,
                )

            if harmony:
                hf = harmony[s_idx]
                if hf > 0:
                    hold_steps = 1
                    k = s_idx + 1
                    while k < n_steps and harmony[k] == -1:
                        hold_steps += 1
                        k += 1
                    add_voice(
                        self._tone_mono(hf, hf, step_dur * hold_steps * 0.92, "flute", 0.045, 0.03, 0.10, lp=0.35, vibrato=0.004),
                        start,
                        -0.35,
                    )

            if drums:
                beat = s_idx % 4
                kick_gain = 0.20 * intensity
                if beat == 0:
                    add_voice(self._tone_mono(115, 42, 0.13, "sine", kick_gain, 0.002, 0.07, lp=0.4), start, 0.0)
                elif beat == 2:
                    add_voice(self._tone_mono(105, 40, 0.11, "sine", kick_gain * 0.75, 0.002, 0.06, lp=0.4), start, 0.0)
                    add_voice(self._tone_mono(620, 180, 0.085, "noise", 0.085 * intensity, 0.002, 0.05, lp=0.42), start, 0.14)
                elif beat == 1:
                    add_voice(self._tone_mono(1400, 900, 0.03, "noise", 0.030 * intensity, 0.002, 0.02, lp=0.5), start, -0.28)
                else:
                    add_voice(self._tone_mono(1600, 1100, 0.025, "noise", 0.022 * intensity, 0.002, 0.015, lp=0.5), start, 0.3)
                if beat == 3 and (s_idx // 4) % 2 == 1:
                    add_voice(self._tone_mono(200, 110, 0.07, "sine", 0.08 * intensity, 0.002, 0.04, lp=0.35), start, -0.15)

        # 3. Mastering: ping-pong echo, soft limiter and tiny edge fades for click-free loops
        d_l = int(SAMPLE_RATE * 0.085)
        d_r = int(SAMPLE_RATE * 0.135)
        fade_in = int(SAMPLE_RATE * 0.008)
        fade_out = int(SAMPLE_RATE * 0.025)
        out = array.array("h")
        for i in range(total_samples):
            lv = left[i] + (right[i - d_l] * 0.16 if i >= d_l else 0.0)
            rv = right[i] + (left[i - d_r] * 0.16 if i >= d_r else 0.0)
            edge = 1.0
            if i < fade_in:
                edge = i / fade_in
            elif i > total_samples - fade_out:
                edge = max(0.0, (total_samples - i) / fade_out)
            lv = math.tanh(lv * 1.15 * edge) * 0.92
            rv = math.tanh(rv * 1.15 * edge) * 0.92
            out.append(max(-32767, min(32767, int(lv * 32767))))
            out.append(max(-32767, min(32767, int(rv * 32767))))
        return pygame.mixer.Sound(buffer=out.tobytes())

    def _build_music(self):
        # Note frequencies (Hz)
        D3, F3, G3, A3, Bb3, C4, D4, E4, F4, G4, A4, Bb4, B4, C5, D5, E5, F5, G5, A5 = (
            146.83, 174.61, 196.00, 220.00, 233.08, 261.63, 293.66, 329.63,
            349.23, 392.00, 440.00, 466.16, 493.88, 523.25, 587.33, 659.25,
            698.46, 783.99, 880.00,
        )
        # -1 = sustain previous melody note, 0 = rest
        # 1. Title: Majestic Fantasy Harp, Strings & Flute in D minor (8 bars)
        self.music_tracks["title"] = self._build_rich_track(
            step_dur=0.36,
            chords=[
                (D3, F3, A3), (Bb3, D4, F4), (G3, Bb3, D4), (A3, 277.18, E4),
                (D3, F3, A3), (C4, E4, G4), (Bb3, D4, F4), (A3, 277.18, E4),
            ],
            arp_pattern=[0, 1, 2, 1, 2, 1, 0, 1],
            harmony=[
                F4, -1, D4, D4, F4, -1, A4, -1, G4, G4, F4, E4, F4, -1, -1, 0,
                A4, -1, D5, C5, A4, -1, G4, -1, F4, F4, E4, D4, C4, -1, -1, 0,
            ],
            melody=[
                A4, -1, F4, G4, A4, -1, D5, -1, C5, Bb4, A4, G4, A4, -1, -1, 0,
                D5, -1, F5, E5, D5, -1, C5, -1, Bb4, A4, G4, F4, E4, -1, -1, 0,
            ],
            drums=False,
            bass_wave="pad",
            lead_wave="flute",
            pad_wave="pad",
            bell_arp=True,
        )

        # 2. Explore: Atmospheric Dungeon Lute, Choir & Flute (8 bars)
        self.music_tracks["explore"] = self._build_rich_track(
            step_dur=0.31,
            chords=[
                (A3, C4, E4), (F3, A3, C4), (C4, E4, G4), (G3, 246.94, D4),
                (D3, F3, A3), (A3, C4, E4), (E4, 311.13, 392.00), (A3, C4, E4),
            ],
            arp_pattern=[0, 2, 1, 2, 0, 2, 1, 2],
            harmony=[
                C5, -1, 0, A4, A4, -1, F4, 0, E4, -1, F4, A4, G4, -1, -1, 0,
                A4, -1, C5, E5, C5, -1, A4, 0, G4, -1, E4, C4, E4, -1, -1, 0,
            ],
            melody=[
                E5, -1, 0, D5, C5, -1, A4, 0, G4, -1, A4, C5, B4, -1, -1, 0,
                F4, -1, G4, A4, E4, -1, C5, 0, B4, -1, G4, E4, A4, -1, -1, 0,
            ],
            drums=False,
            lead_wave="flute",
            pad_wave="choir",
            bell_arp=True,
        )

        # 3. Battle: Energetic Heroic Combat Rhythm (8 bars)
        self.music_tracks["battle"] = self._build_rich_track(
            step_dur=0.185,
            chords=[
                (D3, F3, A3), (Bb3, D4, F4), (C4, E4, G4), (A3, C4, E4),
                (D3, F3, A3), (G3, Bb3, D4), (Bb3, D4, F4), (A3, 277.18, E4),
            ],
            arp_pattern=[0, 1, 2, 2, 0, 1, 2, 1],
            harmony=[
                A4, 0, F4, A4, D5, -1, A4, G4, C5, 0, A4, C5, E4, -1, 0, 0,
                A4, C5, D5, A4, D5, -1, C5, Bb4, Bb4, A4, F4, G4, G4, -1, 0, 0,
            ],
            melody=[
                D5, 0, A4, D5, F5, -1, D5, C5, E5, 0, C5, E5, A4, -1, 0, 0,
                D5, E5, F5, D5, G5, -1, F5, D5, F5, E5, D5, C5, E5, -1, 0, 0,
            ],
            drums=True,
            bass_wave="triangle",
            lead_wave="pluck",
            pad_wave="pad",
            intensity=1.0,
        )

        # 4. Boss: Dramatic High-Stakes Orchestral Ostinato (8 bars)
        self.music_tracks["boss"] = self._build_rich_track(
            step_dur=0.16,
            chords=[
                (164.81, 196.00, 246.94), (130.81, 164.81, 196.00),
                (146.83, 185.00, 220.00), (123.47, 146.83, 185.00),
                (130.81, 164.81, 196.00), (110.00, 130.81, 164.81),
                (123.47, 155.56, 185.00), (164.81, 196.00, 246.94),
            ],
            arp_pattern=[0, 2, 1, 2, 0, 2, 1, 2],
            harmony=[
                E5, 0, E5, 659.25, 783.99, -1, 739.99, 659.25, 587.33, 0, 659.25, 587.33, 493.88, -1, 0, 0,
                523.25, 587.33, 659.25, 523.25, 698.46, -1, 659.25, 587.33, 493.88, -1, 493.88, 622.25, E5, -1, -1, 0,
            ],
            melody=[
                E5, 0, E5, 659.25, 783.99, -1, 739.99, 659.25, 587.33, -1, 659.25, 587.33, 493.88, -1, 0, 0,
                523.25, 587.33, 659.25, 523.25, 698.46, -1, 659.25, 587.33, 622.25, -1, 493.88, 622.25, E5, -1, -1, 0,
            ],
            drums=True,
            bass_wave="saw",
            lead_wave="pluck",
            pad_wave="choir",
            intensity=1.2,
        )

    # ------------------------------------------------------------------
    # Playback controls
    # ------------------------------------------------------------------

    def play(self, name):
        if not self.enabled or self.muted:
            return
        snd = self.sounds.get(name)
        if snd:
            snd.play()

    def play_music(self, track_name):
        if not self.enabled:
            return
        if self.music_muted or self.muted:
            if self.music_channel:
                self.music_channel.stop()
            self.current_track = track_name
            return
        if track_name == self.current_track and self.music_channel and self.music_channel.get_busy():
            return
        track = self.music_tracks.get(track_name)
        if track and self.music_channel:
            self.current_track = track_name
            self.music_channel.set_volume(0.62)
            self.music_channel.play(track, loops=-1, fade_ms=500)

    def toggle_mute(self):
        self.muted = not self.muted
        if not self.enabled:
            return self.muted
        if self.muted:
            if self.music_channel:
                self.music_channel.stop()
        else:
            track = self.current_track
            self.current_track = None
            if track:
                self.play_music(track)
        return self.muted

    def toggle_music(self):
        self.music_muted = not self.music_muted
        if not self.enabled:
            return self.music_muted
        if self.music_muted:
            if self.music_channel:
                self.music_channel.stop()
        else:
            track = self.current_track
            self.current_track = None
            if track and not self.muted:
                self.play_music(track)
        return self.music_muted
