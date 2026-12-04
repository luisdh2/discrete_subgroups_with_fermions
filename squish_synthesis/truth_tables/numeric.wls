(* Convert exported symbolic angle/eigenvalue strings to high-precision numbers. Usage: wolframscript -file numeric.wls GROUP *)
grp = $ScriptCommandLine[[2]];
rows = Import[grp <> "_angles.json", "RawJSON"];
out = Table[<|"idx" -> r[[1]],
   "angles" -> N[ToExpression[r[[2]]], 16],
   "eig_arg_over_2pi" -> Mod[N[Arg[ToExpression[r[[4]]]]/(2 Pi), 16], 1]|>, {r, rows}];
Export[grp <> "_numeric.json", out, "RawJSON"];
Print[grp, " ok ", Length[out]];
