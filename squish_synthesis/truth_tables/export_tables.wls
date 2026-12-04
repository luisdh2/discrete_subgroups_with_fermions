(* Run Luis's euler_angles.nb definitions and export, per group, element index -> Euler angles + eigenvalues.
   Usage: wolframscript -file export_tables.wls GROUP *)
grp = $ScriptCommandLine[[2]];
nb = Import["euler_angles.nb", "Notebook"];
cells = Cases[nb, Cell[c_, "Input" | "Code", ___] :> c, Infinity];
ToExpression[cells[[1]], StandardForm];                       (* definitions *)
c2 = StringReplace[ToString[ToExpression[cells[[2]], StandardForm, HoldForm], InputForm],
       {"HoldForm[" -> "", "G = S108" -> "G = " <> grp}];
ToExpression[StringDrop[c2, -1]];                              (* sets G, Gp, idxs *)
ea = If[MemberQ[{Q8, BT, BO}, G], SU2Angles[G], SU3Angles[G, Gp]];
rows = Table[{idxs[[n]], ToString[ea[[n, 1]], InputForm], ToString[N[ea[[n, 2]], 12], InputForm],
              ToString[ea[[n, 2]], InputForm]}, {n, Length[idxs]}];
Print[grp, ": ", Length[rows], " elements; first row: ", rows[[1]]];
Export[grp <> "_angles.json", rows, "JSON"];
