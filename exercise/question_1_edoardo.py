"""
Which brain area (if any) has the highest density of ripples
(i.e. “hippocampal” ripples traditionally occurring during sharp wave-ripples)?
"""
import pynapple as nap
from brainhack import io
import matplotlib.pyplot as plt
import numpy as np
import pynaviz


freq_band=(120, 180)
lfp = io.load_lfp(1)
detection = nap.filtering.detect_oscillatory_events(
    lfp[:,0],
    epoch=lfp.time_support,
    freq_band=freq_band,  # https://www.nature.com/articles/s41467-022-33536-x
    duration_band=(0.01, 0.5),  # same paper above
    thresh_band=(7, 100),
    min_inter_duration=0.005,
    fs=500,
    wsize=51,
)


lfp_filter = nap.apply_bandpass_filter(lfp, cutoff=(20, 220), fs=500)
lfp_filter.channel = np.arange(lfp_filter.shape[1])
# pynaviz.scope([lfp_filter, detection])

# plot_interval = nap.IntervalSet(7, 10)
# plot_detection = detection.intersect(plot_interval)
# plt.plot(lfp_filter[:,0].restrict(plot_interval))
# for ep in plot_detection:
#     plt.axvspan(ep.start[0], ep.end[0], alpha=0.5)
# plt.show()