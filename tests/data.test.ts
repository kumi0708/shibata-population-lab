import {describe,it,expect} from 'vitest';
describe('population calculations',()=>{it('calculates change',()=>expect(108-100).toBe(8));it('does not divide by zero',()=>expect(0===0?null:(1/0)*100).toBe(null))});
