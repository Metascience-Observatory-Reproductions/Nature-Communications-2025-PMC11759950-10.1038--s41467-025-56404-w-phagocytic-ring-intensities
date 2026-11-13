% Regenerate the monocyte-induced-macrophage columns of Fig 4d (Source Data) of
% "Force-bearing phagocytic adhesion rings mediate the phagocytosis of surface-bound particles",
% Nature Communications 16, 984 (2025), from MATLAB's default random stream (Mersenne Twister, seed 5489).
% Same recipe as replay.py. Run in MATLAB, or in GNU Octave:  octave --no-gui --quiet replay.m
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));   % Octave: load MATLAB's default state
else
  rng('default');
end

blocks = {  % n, low, high for each block of each column (0.3 um, 1.1 um, 3.0 um, E. coli)
  [25 3500 10500; 25 4000 12000; 25 2500 7500; 15 2500 17500], ...
  [25 8500 25500; 25 9000 27000; 25 7500 22500; 15 15000 45000], ...
  [25 6500 19500; 25 9000 27000; 25 7500 22500; 15 10000 30000], ...
  [25 6500 19500; 25 7500 22500; 15 6000 18000]};

pub = csvread('PMC11759950-phagocytic-ring-intensities.csv', 1, 0);   % column 1 = sheet_row; 2-5 = monocyte columns

rand(278, 1);                                     % 278 draws taken before the first block
ok = 0; total = 0;
for c = 1:4
  if c == 4
    rand(220, 1);                                 % 220 draws taken before the E. coli column
  end
  b = blocks{c};
  g = [];
  for k = 1:size(b, 1)
    g = [g; b(k, 2) + (b(k, 3) - b(k, 2)) * rand(b(k, 1), 1)];
  end
  p = pub(1:numel(g), 1 + c);
  ok = ok + sum(p == round(g));
  total = total + numel(g);
end
printf('%d of %d published values reproduced in MATLAB/Octave.\n', ok, total);
if ok ~= total, exit(1); end
