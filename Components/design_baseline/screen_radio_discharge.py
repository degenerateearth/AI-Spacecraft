"""Component screening arithmetic only; refuses to claim rail discharge time."""
import json
from pathlib import Path
b=Path(__file__).resolve().parent
i=json.loads((b/'D1-COM-001_discharge_inputs.json').read_text())
r=i['resistance_ohm'];tol=i['resistance_tolerance'];tc=i['tcr_per_C']
dt=max(abs(t-i['reference_C']) for t in i['screening_temperature_C'])
rlo=r*(1-tol)*(1-tc*dt);rhi=r*(1+tol)*(1+tc*dt)
v=i['rail_ceiling_V'];threshold=i['isolation_threshold_V']
assert rlo>0 and threshold<v
out={'classification':'CALCULATED_COMPONENT_SCREENING_NOT_SIMULATION_OR_TEST',
     'resistance_min_ohm':rlo,'resistance_max_ohm':rhi,
     'maximum_on_current_A':v/rlo,'maximum_on_dissipation_W':v*v/rlo,
     'nominal_3V3_dissipation_W':3.3**2/r,
     'injection_current_ceiling_A_for_below_threshold':threshold/rhi,
     'ceiling_is_strict_inequality':True,
     'time_to_isolation_s':None,
     'closure':'OPEN: total off-state injection over rail decay, total capacitance, in-circuit resistor temperature and derating remain unresolved.',
     'excluded_effects':['Long-term resistor drift not yet budgeted','Radiation drift','Faulted-short upstream switch','Board contamination/leakage','Unspecified component leakage in intermediate-voltage states']}
print(json.dumps(out,indent=2))
