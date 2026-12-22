# Uniform Per-Module Ablation Results — Full Edge-IIoTset (22/22 Scenarios, Local Single-Machine)

                      scenario       source accuracy macro_f1 mitm_rec fp_rec drift_l2 upload_mb sim_t_s sim_c_s p95_avg  drop oom gap_alerts
                     m1_01_iid    new_local    77.78    74.37    100.0   53.5    3.230    11.662    24.3    2.13    1.02  0.00   0          5
           m1_02_dirichlet_a10    new_local    75.62    71.72    100.0   69.0    3.419    11.662    33.3    2.11    1.31  0.00   0         16
           m1_03_dirichlet_a05    new_local    72.86    66.80     37.4   57.0    3.597    11.662    28.0    2.11    1.12  0.00   0         26
           m1_04_dirichlet_a01    new_local    68.35    55.91     25.5   95.0    3.936    11.662    37.8    2.10    1.54  0.00   0         49
          m1_05_label_shard_m3    new_local    52.05    41.16     25.5    9.0    3.076    11.662    33.6    2.10    1.33  0.00   0         64
             m2_01_homogeneous reused_local    72.86    66.80     37.4   57.0    3.597    11.662    28.0    2.11    1.12  0.00   0         26
     m2_02_heterogeneous_5tier    new_local    72.41    66.94     37.4   66.5    3.215    11.662   135.4   84.75    2.19  0.00   2         20
           m2_03_fedprox_mu005    new_local    71.41    64.38     28.4   52.0    0.940    11.662   147.6   84.75    2.14  0.00   2         33
               m3_01_noop_fp32    new_local    75.06    69.40     37.4   67.5    3.540    11.662    66.4   40.16    1.05  0.00   0         17
                    m3_02_fp16    new_local    73.70    67.96     37.4   67.0    3.600     5.831    46.5   20.40    1.07  0.00   0         18
          m3_03_layer_adaptive    new_local    72.70    68.81     37.4   73.0    3.596     5.959    47.5   20.83    1.08  0.00   0         15
             m4_01_noop_policy reused_local    72.41    66.94     37.4   66.5    3.215    11.662   135.4   84.75    2.19  0.00   2         20
       m4_02_deadline_drop_10s    new_local    73.73    65.16     23.5   23.0    3.251    11.662    61.9   41.61    2.18  0.20   2         30
m4_03_partial_participation_06    new_local    75.21    68.92     29.6   65.5    3.762     6.997    27.8    2.11    1.09  0.00   0         15
            m5_01_clean_fedavg reused_local    72.86    66.80     37.4   57.0    3.597    11.662    28.0    2.11    1.12  0.00   0         26
    m5_02_signflip_1of5_fedavg    new_local    61.20    49.36     36.6    9.0    4.769    11.662    28.2    2.11    1.12  0.00   0         88
 m5_03_signflip_1of5_fedmedian    new_local    67.53    58.36     37.4   24.5    3.806    11.662    28.1    2.11    1.11  0.00   0         34
m5_04_signflip_1of5_fedtrimmed    new_local    67.56    59.20     37.4   21.0    3.878    11.662    29.5    2.11    1.14  0.00   0         50
 m5_05_signflip_3of5_fedmedian    new_local     6.72     4.72      0.0    2.5   24.941    11.662    28.0    2.11    1.12  0.00   0        247
            m6_01_noop_privacy reused_local    72.86    66.80     37.4   57.0    3.597    11.662    28.0    2.11    1.12  0.00   0         26
             m6_02_gaussian_dp    new_local    66.82    59.09     85.6   57.5    4.653    11.662    29.3    2.11    1.14  0.00   0         79
    m6_03_adaptive_gaussian_dp    new_local    66.76    56.76     25.5   10.5    4.560    11.662    29.0    2.11    1.13  0.00   0         74
