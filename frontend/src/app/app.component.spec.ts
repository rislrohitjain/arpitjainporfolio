import { provideHttpClient } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';

import { AppComponent } from './app.component';
import { PortfolioPageComponent } from './pages/portfolio-page.component';

describe('AppComponent & PortfolioPageComponent', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [AppComponent, PortfolioPageComponent],
      providers: [provideRouter([]), provideHttpClient()],
    }).compileComponents();
  });

  it('should create the app shell', () => {
    const fixture = TestBed.createComponent(AppComponent);
    expect(fixture.componentInstance).toBeTruthy();
  });

  it('should render Arpit Jain portfolio header and Rohit Jain footer credit', () => {
    const fixture = TestBed.createComponent(PortfolioPageComponent);
    fixture.detectChanges();
    const compiled = fixture.nativeElement as HTMLElement;
    expect(compiled.querySelector('.brand-title')?.textContent).toContain('Arpit Jain');
    expect(compiled.querySelector('h1')?.textContent).toContain('Arpit Jain');
    expect(compiled.querySelector('.developer-credit-box')?.textContent).toContain('Rohit Jain');
  });
});
