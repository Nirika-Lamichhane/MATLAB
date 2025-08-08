% 1. Causal/Non-Causal Check for discrete signals

x = input('Enter the signal values: ');
n = input('Enter the corresponding time indices: ');

% Check causality: all values before n = 0 should be 0
isNonCausal = any(n < 0 & x ~= 0);

if isNonCausal
    disp('The signal is NON-CAUSAL.');
else
    disp('The signal is CAUSAL.');
end
