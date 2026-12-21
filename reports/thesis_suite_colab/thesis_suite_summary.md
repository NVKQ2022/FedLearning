# Thesis Suite Results — Full 18/18 Scenarios (Edge-IIoTset & TON_IoT)

                       scenario  accuracy  macro_f1  last_drift_l2  effective_upload_mb  sim_time_sec  max_p95_avg  avg_dropped_ratio  max_oom_alerts  class_gap_alerts
     00_centralized_upper_bound     84.78     79.93            NaN                  NaN           NaN          NaN                NaN               0                 0
         01_fedavg_iid_baseline     77.20     74.09          3.304               11.662          51.6         1.41                0.0               0                 8
           02_fedavg_noniid_a05     73.84     68.24          3.585               11.662          55.5         1.52                0.0               0                24
          03_mod1_dirichlet_a01     68.28     55.86          3.856               11.662          75.0         1.73                0.0               0                52
         04_mod1_label_shard_m3     57.85     45.21          3.043               11.662          62.9         1.69                0.0               0                56
    05_mod2_het_profiles_fedavg     69.73     56.74          3.806               11.662         168.0         2.01                0.0               3                47
   06_mod2_het_profiles_fedprox     63.51     52.07          0.920               11.662         181.9         2.04                0.0               3                50
              07_mod3_comm_fp16     73.97     68.19          3.581                5.831          72.7         1.31                0.0               0                19
    08_mod3_comm_layer_adaptive     73.66     68.20          3.613                5.959          75.5         1.35                0.0               0                18
09_mod4_straggler_deadline_drop     65.52     50.52          3.913               11.662         121.2         2.04                0.2               2                49
  10_mod4_partial_participation     61.78     51.11          3.232               11.662          37.2         1.70                0.0               0                49
        11_mod5_sec_1of5_fedavg     28.74     21.00         12.485               11.662          71.9         1.79                0.0               0               154
     12_mod5_sec_1of5_fedmedian     50.46     37.00          5.405               11.662          74.0         1.77                0.0               0                84
    13_mod5_sec_1of5_fedtrimmed     51.54     35.93          5.446               11.662          79.1         1.82                0.0               0                85
     14_mod5_sec_3of5_fedmedian     17.67      7.76         24.845               11.662          81.9         1.85                0.0               0               171
    15_mod6_privacy_gaussian_dp     65.00     52.82          4.749               11.662          58.1         1.49                0.0               0               125
         16_mod6_privacy_agc_dp     62.11     50.49          4.593               11.662          55.2         1.35                0.0               0               114
       17_cross_dataset_ton_iot     76.31     69.43          2.693                3.605         496.8         1.83                0.0               0                25
