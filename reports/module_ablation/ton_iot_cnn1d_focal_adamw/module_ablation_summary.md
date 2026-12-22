# Uniform Per-Module Ablation Results — Full TON_IoT + Tabular1DCNN (22/22 Scenarios)

                      scenario source  accuracy  macro_f1  mitm_rec  drift_l2  upload_mb  sim_t_s  sim_c_s  p95_avg  drop  oom  gap_alerts
                     m1_01_iid    new     91.03     81.74       1.4     1.756      3.605    229.5     0.76     1.18   0.0    0           0
           m1_02_dirichlet_a10    new     89.52     79.91       0.5     2.238      3.605    263.5     0.76     1.58   0.0    0           6
           m1_03_dirichlet_a05    new     88.66     78.93       0.0     2.495      3.605    248.0     0.77     1.50   0.0    0           9
           m1_04_dirichlet_a01 reused     76.31     69.43      45.5     2.693      3.605    496.8     0.76     1.83   0.0    0          25
          m1_05_label_shard_m3    new     45.72     27.17       0.0     2.774      3.605    343.2     0.76     1.82   0.0    0          58
             m2_01_homogeneous reused     88.66     78.93       0.0     2.495      3.605    248.0     0.77     1.50   0.0    0           9
     m2_02_heterogeneous_5tier    new     89.62     80.08       0.0     2.178      3.605    470.7    27.83     2.16   0.0    2          15
           m2_03_fedprox_mu005    new     78.58     69.59       0.0     0.770      3.605    528.6    27.83     1.97   0.0    2          14
               m3_01_noop_fp32    new     89.50     79.62       0.0     2.483      3.605    276.1    12.86     1.51   0.0    0          12
                    m3_02_fp16    new     89.43     79.93       0.0     2.476      1.803    291.2     6.74     1.49   0.0    0          13
          m3_03_layer_adaptive    new     89.79     80.23       0.0     2.501      1.830    267.1     6.83     1.50   0.0    0          13
             m4_01_noop_policy reused     89.62     80.08       0.0     2.178      3.605    470.7    27.83     2.16   0.0    2          15
      m4_02_deadline_drop_auto    new     89.74     80.00       0.0     2.182      3.605    263.5     3.58     2.06   0.2    2          18
m4_03_partial_participation_06    new     89.93     81.44       6.2     2.628      2.163    224.6     0.76     1.39   0.0    0          11
            m5_01_clean_fedavg reused     88.66     78.93       0.0     2.495      3.605    248.0     0.77     1.50   0.0    0           9
    m5_02_signflip_1of5_fedavg    new     82.20     72.53       0.0     2.889      3.605    323.7     0.76     1.55   0.0    0          18
 m5_03_signflip_1of5_fedmedian    new     88.54     79.47       4.8     2.830      3.605    314.0     0.76     1.45   0.0    0          17
m5_04_signflip_1of5_fedtrimmed    new     89.81     80.11       0.0     2.683      3.605    296.7     0.76     1.47   0.0    0          24
 m5_05_signflip_3of5_fedmedian    new     12.98      4.34       0.0    50.262      3.605    330.1     0.76     1.51   0.0    0         126
            m6_01_noop_privacy reused     88.66     78.93       0.0     2.495      3.605    248.0     0.77     1.50   0.0    0           9
             m6_02_gaussian_dp    new     63.46     49.59       0.0     4.653      3.605    283.0     0.76     1.38   0.0    0         113
    m6_03_adaptive_gaussian_dp    new     69.85     57.10       0.0     4.659      3.605    323.8     0.76     1.51   0.0    0          94
