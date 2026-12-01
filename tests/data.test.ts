import {describe,it,expect} from 'vitest';
import {csvText,periodOrder,populationChange} from '../src/data-utils';
describe('population calculations',()=>{
  it('calculates change and rate',()=>expect(populationChange(108,100)).toEqual({value:8,rate:8}));
  it('does not divide by zero',()=>expect(populationChange(1,0)).toEqual({value:1,rate:null}));
  it('orders Japanese monthly labels',()=>expect(periodOrder('令和8年10月')).toBeGreaterThan(periodOrder('令和5年12月')));
  it('escapes csv cells',()=>expect(csvText([['a"b',10]])).toContain('"a""b","10"'));
});
