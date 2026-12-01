import {test,expect} from '@playwright/test';
test('operates all six official-data modes',async({page})=>{
  await page.goto('/');
  await expect(page.getByRole('heading',{name:'SHIBATA / POPULATION LAB'})).toBeVisible();
  await expect(page.getByText('実データ接続済み')).toBeVisible();
  await page.getByRole('button',{name:/滞在人口/}).click();
  await expect(page.getByRole('heading',{name:'滞在人口'})).toBeVisible();
  await expect(page.getByText(/住民基本台帳人口とは異なる/)).toBeVisible();
  await page.getByRole('button',{name:/時間帯別人流/}).click();
  await expect(page.getByRole('heading',{name:'時間帯別人流'})).toBeVisible();
  await page.getByRole('button',{name:/来訪者・居住地域/}).click();
  await expect(page.getByText('新発田市内')).toBeVisible();
  await page.getByRole('button',{name:/人口増減/}).click();
  await expect(page.getByText('同一地域コードのみ比較')).toBeVisible();
  await page.getByRole('button',{name:/将来人口推計/}).click();
  await expect(page.getByText('公的推計',{exact:true})).toBeVisible();
  await page.getByRole('button',{name:'3D PULSE'}).click();
  await expect(page.locator('.mapstamp')).toContainText('3D');
  await page.screenshot({path:'docs/screenshots/app-desktop.png',fullPage:true});
});

test('keeps controls usable on mobile',async({page})=>{
  await page.setViewportSize({width:390,height:844});
  await page.goto('/?mode=stay');
  await expect(page.getByRole('heading',{name:'滞在人口'})).toBeVisible();
  await page.screenshot({path:'docs/screenshots/app-mobile.png',fullPage:true});
});
