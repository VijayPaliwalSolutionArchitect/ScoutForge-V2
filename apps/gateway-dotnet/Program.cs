using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowAll", p => p.AllowAnyOrigin().AllowAnyMethod().AllowAnyHeader());
});

var app = builder.Build();

app.UseCors("AllowAll");

app.MapGet("/healthz", () => Results.Ok(new { status = "healthy", service = "scoutforge-edge-gateway-dotnet8" }));
app.MapGet("/", () => Results.Ok(new { message = "ScoutForge .NET 8 Edge Gateway Active" }));

app.Run();
